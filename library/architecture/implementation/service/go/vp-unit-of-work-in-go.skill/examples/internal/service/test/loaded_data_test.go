package test

import (
	"bytes"
	"context"
	"log/slog"
	"strings"
	"testing"

	"github.com/example/todo/internal/api/core/rpcstatus"
	commandlogging "github.com/example/todo/internal/command/middleware/logging"
	"github.com/example/todo/internal/command/pipeline"
	"github.com/example/todo/internal/domain/entity"
	"github.com/example/todo/internal/infrastructure/postgres"
	"github.com/example/todo/internal/infrastructure/postgres/migrations"
	"github.com/example/todo/internal/infrastructure/postgres/postgrestest"
	"github.com/example/todo/internal/infrastructure/postgres/tables"
	"github.com/example/todo/internal/service"
)

func TestRejectedStoredTitleIsInternal(t *testing.T) {
	ctx := context.Background()
	database, err := postgrestest.Create(ctx)
	if err != nil {
		t.Fatal(err)
	}
	defer database.Drop(ctx)
	db, err := postgres.Open(database.Config)
	if err != nil {
		t.Fatal(err)
	}
	defer db.Close()
	if err := postgres.Migrate(ctx, db, migrations.Files); err != nil {
		t.Fatal(err)
	}
	pool, err := db.SQL()
	if err != nil {
		t.Fatal(err)
	}
	lists := service.NewItemLists(postgres.NewRepository[tables.ItemRow](db))
	for _, title := range []string{"   ", strings.Repeat("x", 101)} {
		if _, err := pool.ExecContext(ctx, "TRUNCATE list_items"); err != nil {
			t.Fatal(err)
		}
		if _, err := pool.ExecContext(ctx, "INSERT INTO list_items(list_id,title,done) VALUES ($1,$2,false)", "corrupt-list", title); err != nil {
			t.Fatal(err)
		}
		var output bytes.Buffer
		logger := slog.New(slog.NewJSONHandler(&output, nil))
		_, err := commandlogging.Middleware(logger)(ctx, "ListItems", nil, func(ctx context.Context, _ any) (any, error) { return lists.Items(ctx, "corrupt-list") })
		if err == nil || pipeline.KindOf(err) != nil {
			t.Fatalf("stored data kind survived: %v", err)
		}
		code, message := rpcstatus.Of(err)
		if code != rpcstatus.Internal || code.HTTPStatus() != 500 || message != rpcstatus.InternalMessage {
			t.Fatalf("unsafe response: %v %q", code, message)
		}
		if !strings.Contains(output.String(), "command failed") || !strings.Contains(output.String(), "stored item") {
			t.Fatalf("missing diagnostics: %s", output.String())
		}
		_, input := entity.NewItem(title)
		if code, _ := rpcstatus.Of(input); code != rpcstatus.InvalidArgument {
			t.Fatalf("caller input changed: %v", input)
		}
	}
}
