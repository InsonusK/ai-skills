#!/usr/bin/env python3
"""Render all guide modes and execute their curl via CLI fixtures, not a deployment."""
from pathlib import Path
import http.server
import re
import subprocess
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[4]
SKILL = ROOT / 'library/devops/core/devops-service-deploy.skill'
TEMPLATES = next((SKILL / 'templates').glob('deploy-*.template')) / 'templates'

class Ready(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path == '/health/ready' else 404)
        self.end_headers()
        self.wfile.write(b'ready')
    def log_message(self, *_):
        pass

for port in (8081, 8080):
    server = http.server.ThreadingHTTPServer(('127.0.0.1', port), Ready)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        values = {'service-name': 'todo', 'registry': 'example.invalid', 'version': '1.0',
                  'namespace': 'test', 'host-port': '18080', 'health-port': str(port), 'date': '20261202'}
        def render(text):
            for key, value in values.items():
                text = text.replace('{' + key + '}', value)
            assert not re.search(r'\{[a-z]+(?:-[a-z]+)*\}', text), text
            return text
        for mode, relative in [('k8s', 'k8s/k8s-deploy.example.md'), ('helm', 'helm/helm-deploy.example.md'),
                               ('compose', 'docker/compose/docker-compose-deploy.example.md'),
                               ('stack', 'docker/stack/docker-stack-deploy.example.md')]:
            text = render((TEMPLATES / relative).read_text())
            # Render native manifests as well; Helm Go expressions remain for Helm itself.
            for manifest in (TEMPLATES / relative).parent.glob('*.y*ml'):
                render(manifest.read_text())
            if mode in ('k8s', 'helm'):
                assert f'deployment/todo 18081:{port}' in text
                assert '--address 127.0.0.1' in text
                assert 'http://127.0.0.1:18081/health/ready' in text
                # A fixture cannot exercise Kubernetes forwarding; validate its mapping
                # and execute the URL through a local equivalent of that forward.
                import socketserver
                import socket
                class Forward(socketserver.BaseRequestHandler):
                    def handle(self):
                        with socket.create_connection(('127.0.0.1', port)) as upstream:
                            upstream.sendall(self.request.recv(65536))
                            while data := upstream.recv(65536):
                                self.request.sendall(data)
                class Listener(socketserver.TCPServer):
                    allow_reuse_address = True
                with Listener(('127.0.0.1', 18081), Forward) as forward:
                    worker = threading.Thread(target=forward.serve_forever, daemon=True)
                    worker.start()
                    subprocess.run(['curl', '--fail', '--silent', 'http://127.0.0.1:18081/health/ready'], check=True, capture_output=True)
                    forward.shutdown()
            else:
                command = next(line for line in text.splitlines() if 'curl --fail' in line)
                with tempfile.TemporaryDirectory() as folder:
                    cli = Path(folder) / 'docker'
                    cli.write_text('''#!/usr/bin/env python3
import os, sys
args = sys.argv[1:]
if args[:2] == ['ps', '--filter']:
    assert 'label=com.docker.swarm.service.name=todo_todo' in args
    print('fixture-container')
elif args[:2] == ['compose', 'exec']:
    assert args[2:4] == ['-T', 'todo']
    os.execvp('curl', args[4:])
elif args[0] == 'exec':
    assert args[1] == 'fixture-container'
    os.execvp('curl', args[2:])
else:
    raise SystemExit('unexpected CLI arguments: ' + repr(args))
''')
                    cli.chmod(0o755)
                    import os
                    env = dict(os.environ, PATH=folder + ':' + os.environ['PATH'])
                    if mode == 'stack':
                        selection = next(line for line in text.splitlines() if line.startswith('container_id='))
                        command = selection + '\n' + command
                    subprocess.run(['bash', '-eu', '-c', command], env=env, check=True, capture_output=True)
            print(f'PASS {mode}: API 8080 / health {port}')
        values_text = render((TEMPLATES / 'helm/chart-example/values.yaml').read_text())
        assert f'health:\n  # Container port serving /health/*; use 8080 when shared with the API.\n  port: {port}' in values_text
        deployment = (TEMPLATES / 'helm/chart-example/templates/deployment.yaml').read_text()
        assert deployment.count('port: {{ .Values.health.port }}') == 2
        assert 'path: /health/live' in deployment and 'path: /health/ready' in deployment
    finally:
        server.shutdown()
        server.server_close()
print('All 8 port/mode fixtures passed. Real Kubernetes, Helm and Docker deployments were not exercised.')
