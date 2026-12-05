package test

import (
	"bytes"
	"context"
	"log/slog"
	"strings"
	"testing"

	"github.com/example/todo/internal/api/core/entry"
	commandlogging "github.com/example/todo/internal/command/middleware/logging"
	"github.com/example/todo/internal/command/pipeline"
	"github.com/example/todo/internal/service"
)

func TestInvalidUpstreamEntityIsServiceFailure(t *testing.T) {
	w := &World{answer: `{"items":[{"title":"","done":false}]}`}
	client := w.client()
	defer w.server.Close()
	var output bytes.Buffer
	logger := slog.New(slog.NewJSONHandler(&output, nil))
	_, err := commandlogging.Middleware(logger)(context.Background(), "RemotePlan", nil, func(ctx context.Context, _ any) (any, error) {
		return service.NewRemotePlanner(client).Plan(ctx, []string{"valid caller input"})
	})
	if err == nil || pipeline.KindOf(err) != nil || entry.ExitCode(err) != 1 {
		t.Fatalf("wrong upstream outcome: %v", err)
	}
	if !strings.Contains(output.String(), "command failed") || !strings.Contains(output.String(), "todo service answered") {
		t.Fatalf("missing diagnostics: %s", output.String())
	}
}
