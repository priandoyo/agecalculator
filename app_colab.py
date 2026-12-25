# ============================================================
# Hello World Age Calculator
# Platform : Google Colab
# File     : app_colab.py
# ============================================================

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from datetime import date
from html import escape

from google.colab import output
from google.colab.output import eval_js

import threading
import socket
import requests


# 1. HTTP REQUEST HANDLER
class AgeCalculator(BaseHTTPRequestHandler):

    def do_GET(self):

        # Extract URL parameters
        params = parse_qs(urlparse(self.path).query)

        name = params.get("name", [""])[0]
        birth_year = params.get("year", [""])[0]

        result = ""

        # Calculate age
        if name and birth_year:

            try:
                year = int(birth_year)
                current_year = date.today().year

                if year < 1900 or year > current_year:
                    raise ValueError

                age = current_year - year

                result = (
                    f"Hello {escape(name)}! "
                    f"You are {age} years old."
                )

            except ValueError:
                result = "Invalid birth year!"

        # 2. GENERATE HTML
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Hello World Age Calculator</title>
        </head>

        <body>

            <h1>Hello World!</h1>
            <h2>Age Calculator</h2>

            <form method="GET">

                <label>Your Name:</label>
                <input type="text" name="name" required>

                <br><br>

                <label>Year of Birth:</label>

                <input type="number"
                       name="year"
                       min="1900"
                       max="{date.today().year}"
                       required>

                <br><br>

                <button type="submit">
                    Calculate Age
                </button>

            </form>

            <h3>{result}</h3>

            <hr>

            <p>Native Python HTTP Server</p>
            <p>Running on Google Colab</p>

        </body>
        </html>
        """

        # 3. SEND HTTP RESPONSE
        self.send_response(200)

        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )

        self.end_headers()

        self.wfile.write(html.encode("utf-8"))


# 4. FIND AVAILABLE PORT
sock = socket.socket()

sock.bind(("0.0.0.0", 0))

port = sock.getsockname()[1]

sock.close()


# 5. START HTTP SERVER
server = HTTPServer(
    ("0.0.0.0", port),
    AgeCalculator
)

thread = threading.Thread(
    target=server.serve_forever,
    daemon=True
)

thread.start()

print("Hello World Age Calculator")
print(f"Server running on port: {port}")


# 6. GENERATE GOOGLE COLAB URL
url = eval_js(
    f"google.colab.kernel.proxyPort({port})"
)

print("Application URL:", url)


# 7. DISPLAY APPLICATION IN COLAB
output.serve_kernel_port_as_iframe(
    port,
    height=500
)


# 8. TEST HTTP SERVER
current_year = date.today().year

response = requests.get(
    f"http://127.0.0.1:{port}/?name=Anjar&year=1982"
)

expected_age = current_year - 1982

print("\n--- HTTP TEST ---")

print("HTTP Status:", response.status_code)

print(
    "Response contains Anjar:",
    "Hello Anjar!" in response.text
)

print(
    "Response contains age:",
    f"{expected_age} years old" in response.text
)
