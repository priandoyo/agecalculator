
# Hello World Age Calculator

A simple web application built with Python's native `http.server` module. It accepts a name and year of birth, calculates the age, and returns an HTML page.

This repository contains two versions for different execution environments:

| File | Environment | Execution |
|---|---|---|
| `app_colab.py` | Google Colab | Notebook execution with Colab proxy |
| `app.py` | Google Cloud Shell | Native Python HTTP server |

Both versions use the same application logic and Python standard libraries. No Flask, Django, or Gradio is required.

---

## 1. Google Colab

**Shortcut: Open Colab, paste one cell, and run.**

### Step 1. Open Google Colab

https://colab.research.google.com/

Create a new notebook.

### Step 2. Run the application

Copy and execute this code in a notebook cell:

```python
!wget -q https://raw.githubusercontent.com/priandoyo/agecalculator/main/app_colab.py -O app_colab.py

%run app_colab.py
```

That's it!

The notebook will:
- Download `app_colab.py` from GitHub.
- Start the Python HTTP server.
- Automatically allocate an available port.
- Generate a Google Colab proxy URL.
- Display the application inside the notebook.
- Run an HTTP test.

### Expected output

```text
Hello World Age Calculator
Server running on port: XXXXX
Application URL: https://...
```

The application will appear inside the Colab notebook.

### Colab architecture

```text
Google Colab Notebook
        |
        v
    app_colab.py
        |
        v
 Python HTTP Server
        |
        v
   Colab Proxy
        |
        v
    Web Browser
```

---

## 2. Google Cloud Shell

**Shortcut: Clone the repository and run Python.**

### Step 1. Open Google Cloud Shell

https://shell.cloud.google.com/

Open the terminal.

### Step 2. Clone the repository

```bash
git clone https://github.com/priandoyo/agecalculator.git

cd agecalculator
```

### Step 3. Run the application

```bash
python3 app.py
```

### Expected output

```text
Hello World Age Calculator
Running on port: 8080
Press CTRL+C to stop the server
```

### Step 4. Open the application

In the Google Cloud Shell toolbar:

1. Click **Web Preview**.
2. Select **Preview on port 8080**.
3. Your application will open in a browser.

### Update the application

After the initial clone, use:

```bash
cd agecalculator

git pull

python3 app.py
```

Stop the application with:

```text
CTRL+C
```

### Cloud Shell architecture

```text
Google Cloud Shell
        |
        v
    Git Pull
        |
        v
      app.py
        |
        v
 Python HTTP Server
        |
        v
 Cloud Shell Web Preview
        |
        v
    Web Browser
```

---

## 3. Test the application

You can test the application using `curl`.

Run this command from another terminal while the server is running:

```bash
curl "http://127.0.0.1:8080/?name=Anjar&year=1982"
```

Expected result (in 2026):

```text
Hello Anjar! You are 44 years old.
```

The actual HTTP response contains the complete HTML webpage.

The Colab version also includes an automated HTTP test using Python's `requests` library.

---

## 4. How the application works

The application follows a basic HTTP request-response cycle.

1. The browser sends an HTTP GET request.
2. Python extracts the name and birth year from the URL.
3. The application validates the input.
4. Python calculates the age.
5. Python generates an HTML page.
6. The HTTP server returns the HTML to the browser.

### Main Python components

| Component | Responsibility |
|---|---|
| `BaseHTTPRequestHandler` | Handles incoming HTTP requests |
| `HTTPServer` | Runs the HTTP server |
| `urlparse` | Parses the request URL |
| `parse_qs` | Extracts query parameters |
| `date` | Gets the current year |
| `html.escape` | Escapes user input before inserting it into HTML |
| `HTML` | Provides the web interface |

---

## 5. Colab vs Cloud Shell

| Feature | Google Colab | Google Cloud Shell |
|---|---|---|
| Python file | `app_colab.py` | `app.py` |
| GitHub integration | Download raw file | Git clone / pull |
| Execution | Notebook | Linux terminal |
| HTTP server | HTTPServer | HTTPServer |
| Port | Automatically allocated | 8080 by default |
| Server execution | Background thread | Foreground process |
| Browser access | Colab proxy | Web Preview |
| Embedded iframe | Yes | No |
| Dependencies | Colab environment | Python standard library |

### Why two different files?

The application logic is essentially identical.

However, Google Colab and Google Cloud Shell provide different mechanisms for exposing a Python HTTP server to the browser.

**Google Colab:**
- Uses the Colab proxy.
- Generates a browser-accessible URL.
- Displays the application inside a notebook iframe.
- Runs the HTTP server in a background thread.

**Google Cloud Shell:**
- Runs a standard Python HTTP server.
- Uses port 8080 by default.
- Uses Cloud Shell Web Preview to access the application.
- Runs the HTTP server directly in the foreground.

---

## 6. Repository structure

```text
agecalculator/
│
├── app_colab.py
├── app.py
└── README.md
```

| File | Description |
|---|---|
| `app_colab.py` | Google Colab implementation |
| `app.py` | Google Cloud Shell implementation |
| `README.md` | Project documentation |

---

## 7. Requirements

**Google Colab**
- Google account
- Google Colab access
- Internet connection to download the GitHub file

**Google Cloud Shell**
- Google account
- Google Cloud Shell access
- Python 3
- Git

No additional Python packages are required for the Cloud Shell version.

---

## 8. Learning objectives

This project demonstrates:

- Python HTTP server fundamentals.
- HTTP GET requests and responses.
- URL parameters and query strings.
- Dynamic HTML generation.
- Python application execution.
- Network ports and TCP/IP.
- Browser access through port proxying.
- GitHub source code management.
- Application portability across execution environments.

## 9. Next steps

This application can be extended into a platform engineering exercise:

1. Run the application in Google Colab.
2. Run the application in Google Cloud Shell.
3. Package the application using Docker.
4. Deploy the application using Kubernetes.
5. Expose the application through a Kubernetes Service.

The objective is to understand how the same application can be executed and deployed across different computing environments.

---

**Project:** [GitHub - priandoyo/agecalculator](https://github.com/priandoyo/agecalculator)
