from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

LINKS = [
    ("OpenAI", "https://openai.com/"),
    ("Python", "https://www.python.org/"),
    ("GitHub", "https://github.com/"),
]


def render_home_page():
    """Return the root page HTML."""
    link_items = "\n".join(
        f'        <li><a href="{escape(url, quote=True)}">{escape(name)}</a></li>'
        for name, url in LINKS
    )

    return f"""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>My Links</title>
</head>
<body>
    <nav>
        <a href="/about">About</a>
    </nav>
    <h1>My Links</h1>
    <ul>
{link_items}
    </ul>
</body>
</html>
"""


def render_about_page():
    """Return the about page HTML."""
    return """<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>About</title>
</head>
<body>
    <h1>About</h1>
    <p>This is my personal link page.</p>
</body>
</html>
"""


class LinkRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)

        if parsed_path.path == "/":
            body = render_home_page().encode("utf-8")
        elif parsed_path.path == "/about":
            body = render_about_page().encode("utf-8")
        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Not Found")
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer(("", 8000), LinkRequestHandler)
    print("Serving My Links at http://localhost:8000/")
    server.serve_forever()
