from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import argparse
import json
import threading
import webbrowser
from modules.catalog import build
from modules.site import build_site
from modules.archive import get_images

ROOT = Path(__file__).resolve().parent
VERSION = 'V5.0-R2'

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT / 'website'), **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == '/favicon.ico':
            self.send_response(204)
            self.end_headers()
            return
        if u.path != '/api/images':
            return super().do_GET()
        try:
            q = parse_qs(u.query)
            oid, kind = q['orbit'][0], q['kind'][0]
            if oid not in self.server.valid_orbits or kind not in ('wind', 'no-wind', 'clutter'):
                raise ValueError('未知軌道或資料類型')
            result = {'images': get_images(ROOT, oid, kind)}
            status = 200
        except Exception as e:
            result, status = {'error': str(e)}, 502
        b = json.dumps(result, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        try:
            self.wfile.write(b)
        except (BrokenPipeError, ConnectionResetError):
            pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--build-only', action='store_true')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=8766)
    parser.add_argument('--no-browser', action='store_true')
    args = parser.parse_args()
    data, count = build(ROOT)
    build_site(ROOT, data, count)
    print(f'Mars Radar Explorer {VERSION}', flush=True)
    print(f'{count} products / {len(data)} orbits', flush=True)
    print(f'Project: {ROOT}', flush=True)
    if args.build_only:
        return
    try:
        server = ThreadingHTTPServer((args.host, args.port), Handler)
    except OSError:
        if args.host != '127.0.0.1':
            raise
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    server.valid_orbits = {o['id'] for o in data}
    url = f'http://127.0.0.1:{server.server_port}/'
    print(f'Open this NEW website: {url}', flush=True)
    print('Keep Python running while using the website.', flush=True)
    if not args.no_browser:
        threading.Timer(.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == '__main__':
    main()
