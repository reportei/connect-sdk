import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from reportei_connect import WebhookVerificationError, verify_webhook


class Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            event = verify_webhook(body, self.headers.get("Connect-Signature"), os.environ["CONNECT_WEBHOOK_SECRET"])
        except WebhookVerificationError:
            self.send_response(400)
        else:
            if event["type"] == "post.published":
                print("published", event["data"]["object"])
            self.send_response(204)
        self.end_headers()


HTTPServer(("", 3000), Handler).serve_forever()
