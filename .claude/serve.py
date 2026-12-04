# Serve like GitHub Pages: dir/index.html, and 404.html on a miss.
import http.server, os, sys
root = sys.argv[1]
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=root, **k)
    def send_error(s, code, message=None, explain=None):
        if code == 404:
            body = open(os.path.join(root, "404.html"), "rb").read()
            s.send_response(404); s.send_header("Content-Type", "text/html; charset=utf-8")
            s.send_header("Content-Length", str(len(body))); s.end_headers(); s.wfile.write(body)
        else: super().send_error(code, message, explain)
http.server.ThreadingHTTPServer(("127.0.0.1", 8765), H).serve_forever()
