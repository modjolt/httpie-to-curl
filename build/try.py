"""Try an installed download: the printed curl command, run in a shell, must send what HTTPie sends."""
import http.server, json, shutil, subprocess, sys, threading

seen = []


class Handler(http.server.BaseHTTPRequestHandler):
    def do_PUT(self):
        body = self.rfile.read(int(self.headers['Content-Length'])).decode()
        seen.append((self.path, {k: self.headers[k] for k in ('Accept', 'Content-Type', 'Authorization', 'X-A')}, json.loads(body)))
        self.send_response(204)
        self.end_headers()

    def log_message(self, *_):
        pass


server = http.server.HTTPServer(('127.0.0.1', 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}/a'
request = ['-a', 'me:p$w', 'PUT', url, 'q==a b', 'X-A:1', "name=it's \"Dana\" $HOME", 'n:=[1,null]']
run = lambda *args: subprocess.run(args, check=True, stdout=subprocess.PIPE, stdin=subprocess.DEVNULL).stdout.decode()
http_ = [sys.executable, '-m', 'httpie', '--ignore-stdin']
print(run(*http_, '--version').strip(), 'Python', sys.version.split()[0], sys.platform)
command = run(*http_, '--curl', *request).replace('\r\n', '\n')
print(command)
assert command.startswith(f"curl -X PUT '{url}?q=a+b' \\\n  -u 'me:p$w' \\\n"), command
assert not seen, 'nothing may be sent by --curl'
run(*http_, *request)
run(shutil.which('sh'), '-c', command)
assert len(seen) == 2 and seen[0] == seen[1], seen
print('OK: the same request', seen[0])
