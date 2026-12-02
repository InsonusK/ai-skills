#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
: "${TEST_DATABASE_DSN:?Set a PostgreSQL URL whose user may create test databases}"
: "${LOADED_DATA_DOTNET_DSN:?Set the same server as an Npgsql connection string}"
: "${LOADED_DATA_PYTHON:?Set the Python executable with the example pinned dev dependencies installed}"
for vp in postgres unit-of-work row-version http-client client-retry grpc-client; do
  echo "Checking $vp in Go, Python and .NET"
  (cd "$ROOT/library/architecture/implementation/service/go/vp-${vp}-in-go.skill/examples"; go test ./...; go vet ./...)
  (cd "$ROOT/library/architecture/implementation/service/python/vp-${vp}-in-python.skill/examples"; PYTHONPATH=src "$LOADED_DATA_PYTHON" -m pytest -q -m 'not status/todo and not status/broken'; PYTHONPATH=src "$LOADED_DATA_PYTHON" -m mypy)
  TEST_DATABASE_DSN="$LOADED_DATA_DOTNET_DSN" dotnet test "$ROOT/library/architecture/implementation/service/dotnet/vp-${vp}-in-dotnet.skill/examples/Todo.slnx"
done
echo "All 18 examples passed tests and applicable static checks."
