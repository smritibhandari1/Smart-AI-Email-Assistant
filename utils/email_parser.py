
import base64
import re
from html.parser import HTMLParser


class HTMLTextExtractor(HTMLParser):

    def __init__(self):
        super().__init__()
        self.text = []
        self.skip_tags = {"style", "script", "head"}
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.skip_tags:
            self.skip_depth += 1

    def handle_endtag(self, tag):
        if tag in self.skip_tags and self.skip_depth > 0:
            self.skip_depth -= 1

    def handle_data(self, data):
        if self.skip_depth == 0:
            cleaned = data.strip()

            if cleaned:
                self.text.append(cleaned)

    def get_text(self):
        return "\n".join(self.text)


def decode_body(data):

    if not data:
        return ""

    missing_padding = len(data) % 4

    if missing_padding:
        data += "=" * (4 - missing_padding)

    decoded = base64.urlsafe_b64decode(data)

    return decoded.decode("utf-8", errors="replace")


def extract_email_body(payload):

    plain_text = []
    html_text = []

    def process_part(part):

        mime_type = part.get("mimeType", "")
        body_data = part.get("body", {}).get("data")

        if body_data:

            content = decode_body(body_data)

            if mime_type == "text/plain":
                plain_text.append(content)

            elif mime_type == "text/html":

                parser = HTMLTextExtractor()
                parser.feed(content)

                html_text.append(parser.get_text())

        for child in part.get("parts", []):
            process_part(child)

    process_part(payload)

    if plain_text:
        return "\n".join(plain_text)

    if html_text:
        return "\n".join(html_text)

    return "No readable email body found."
