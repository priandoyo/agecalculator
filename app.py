# ============================================================
# Hello World Age Calculator
# Platform : Google Cloud Shell / Linux
# File     : app.py
# ============================================================

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from datetime import date
from html import escape

import os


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
            <p>Running on Google Cloud Shell</p>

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


# 4. CONFIGURE PORT
PORT = int(os.environ.get("PORT", 8080))


# 5. START HTTP SERVER
server = HTTPServer(
    ("0.0.0.0", PORT),
    AgeCalculator
)

print("Hello World Age Calculator")
print(f"Running on port: {PORT}")
print("Press CTRL+C to stop the server")


# 6. RUN SERVER
try:

    server.serve_forever()

except KeyboardInterrupt:

    print("\nServer stopped.")

finally:

    server.server_close()
