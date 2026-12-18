"""CLI + local JSON API for ARA 1446. Binds only to 127.0.0.1:14460."""
from __future__ import annotations
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import PORT, REFERENCE_DATE, VERSION, chart_svg, compare, demo_data
from .web import PAGE


def _print_demo():
    data = demo_data()
    print(f"ARA 1446 — Planetary Weather (demo, {REFERENCE_DATE})")
    for p in data["planets"]:
        print(f"- {p['name']:<8} mean {p['mean_c']:>5}°C  range {p['min_c']}..{p['max_c']}°C  "
              f"pressure {p['pressure_bar']} bar  wind {p['wind_kmh']} km/h ({p['wind_category']})")
    s = data["summary"]
    print(f"{s['count']} planets · hottest {s['hottest']} {s['hottest_mean_c']}°C · "
          f"coldest {s['coldest']} {s['coldest_mean_c']}°C · gap {s['mean_temp_gap_c']}°C · "
          f"windiest {s['windiest']} {s['windiest_kmh']} km/h")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _json(self, obj, status=200):
        body = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/health":
            self._json({"ok": True, "agente": "ara1446", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(demo_data())
        else:
            self._json({"error": "not found"}, 404)

    def do_POST(self):
        if self.path != "/api/compare":
            return self._json({"error": "not found"}, 404)
        try:
            payload = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            self._json(compare(payload.get("planets", [])))
        except (ValueError, json.JSONDecodeError) as exc:
            self._json({"error": str(exc)}, 400)


def serve():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"ARA 1446 at http://127.0.0.1:{PORT}")
    server.serve_forever()


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "-V"):
        print(f"ara1446 {VERSION}")
        return 0
    if not argv or argv[0] == "demo":
        _print_demo()
        return 0
    cmd = argv[0]
    if cmd == "compare" and len(argv) == 2:
        with open(argv[1], encoding="utf-8") as fh:
            payload = json.load(fh)
        print(json.dumps(compare(payload.get("planets", [])), indent=2, ensure_ascii=False))
        return 0
    if cmd == "grafico" and len(argv) == 2:
        with open(argv[1], "w", encoding="utf-8", newline="\n") as fh:
            fh.write(chart_svg())
        print(argv[1])
        return 0
    if cmd == "serve":
        serve()
        return 0
    print("usage: ara1446 [demo|compare <file.json>|grafico <out.svg>|serve|--version]", file=sys.stderr)
    return 2
