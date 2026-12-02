package test

import (
	"bytes"
	"context"
	"github.com/example/todo/gen/client/todo"
	"log/slog"
	"strings"
	"testing"

	"github.com/example/todo/internal/api/core/entry"
	commandlogging "github.com/example/todo/internal/command/middleware/logging"
	"github.com/example/todo/internal/command/pipeline"
	"github.com/example/todo/internal/service"
)

func TestInvalidUpstreamEntityIsServiceFailure(t *testing.T) {
	w := &World{answer: &todo.PlanItemsResponse{Items: []*todo.Item{{Title: "", Done: false}}}}
	if err := w.connect(); err != nil {
		t.Fatal(err)
	}
	defer w.client.Close()
	defer w.server.Stop()
	var output bytes.Buffer
	logger := slog.New(slog.NewJSONHandler(&output, nil))
	_, err := commandlogging.Middleware(logger)(context.Background(), "RemotePlan", nil, func(ctx context.Context, _ any) (any, error) {
		return service.NewRemotePlanner(w.client).Plan(ctx, []string{"valid caller input"})
	})
	if err == nil || pipeline.KindOf(err) != nil || entry.ExitCode(err) != 1 {
		t.Fatalf("wrong upstream outcome: %v", err)
	}
	if !strings.Contains(output.String(), "command failed") || !strings.Contains(output.String(), "todo service answered") {
		t.Fatalf("missing diagnostics: %s", output.String())
	}
}
