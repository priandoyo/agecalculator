# Hello World Age Calculator

A simple web application built using Python's native HTTP server.

This project demonstrates how to build and run the same web application in two different computing environments:

1. **Google Colab** – Notebook-based Python execution.
2. **Google Cloud Shell** – Linux-based Python execution.

The application accepts a user's name and birth year, calculates their age, and displays the result in a web browser.

No Flask, Django, or Gradio is required. Both implementations use Python's built-in HTTP server.

**GitHub Repository:**  
https://github.com/priandoyo/agecalculator

---

# 1. Application Overview

The Hello World Age Calculator is a simple web application that demonstrates fundamental web development concepts.

### Application Features

- Displays a Hello World webpage.
- Accepts a user's name.
- Accepts a year of birth.
- Calculates the user's age.
- Returns the result as an HTML webpage.
- Processes HTTP GET requests.
- Generates dynamic HTML using Python.

### Application Screenshots

**Version 1: Google Colab**

![Age Calculator running on Google Colab](agecalculator-colab.jpg)

The application runs directly inside a Google Colab notebook. Google Colab provides a proxy mechanism that allows the browser to access the Python HTTP server.

**Version 2: Google Cloud Shell**

![Age Calculator running on Google Cloud Shell](agecalculator-cloudshell.jpg)

The application runs as a standard Python process inside a Linux environment. Google Cloud Shell Web Preview provides browser access to the application.

---

# 2. Repository Structure

```text
agecalculator/
│
├── app_colab.py
├── app.py
├── agecalculator-colab.jpg
├── agecalculator-cloudshell.jpg
└── README.md
```

| File | Description |
|---|---|
| app_colab.py | Google Colab implementation |
| app.py | Google Cloud Shell implementation |
| agecalculator-colab.jpg | Colab application screenshot |
| agecalculator-cloudshell.jpg | Cloud Shell application screenshot |
| README.md | Project documentation |

---

# 3. Version 1: Google Colab

## Architecture

Google Colab provides a managed Python notebook environment.

The application runs inside the Colab runtime. However, the Python server is not directly accessible through the browser's localhost address.

Google Colab provides a proxy mechanism to expose the application.

```text
          User Browser
               |
               |
               v
        Google Colab Proxy
               |
               |
               v
       Python HTTP Server
          (Colab Runtime)
               |
               |
               v
        AgeCalculator
               |
               |
               v
         HTML Response
```

## How to Run

**Shortcut: Open Google Colab, copy one cell, and execute.**

### Step 1. Open Google Colab

https://colab.research.google.com/

Create a new notebook.

### Step 2. Download the application from GitHub

Copy and execute:

```python
!wget -q https://raw.githubusercontent.com/priandoyo/agecalculator/main/app_colab.py -O app_colab.py

%run app_colab.py
```

That's it!

Google Colab will download and execute the Python application directly from GitHub.

### Step 3. Access the application

The application will automatically:

1. Start a Python HTTP server.
2. Find an available network port.
3. Generate a Google Colab proxy URL.
4. Display the application inside the notebook.
5. Run an HTTP test.

### Expected output

```text
Hello World Age Calculator
Server running on port: XXXXX
Application URL: https://...
```

The application will appear directly inside your notebook.

## Key Colab Technical Concepts

**1. Notebook Execution**

Google Colab runs Python code inside an interactive notebook environment.

The notebook allows multiple cells to execute independently while sharing the same Python runtime.

**2. Background Threading**

The application uses:

```python
thread = threading.Thread(
    target=server.serve_forever,
    daemon=True
)

thread.start()
```

The HTTP server runs in a background thread.

This allows the main notebook execution to continue generating the application URL, displaying the iframe, and running HTTP tests.

**3. Dynamic Port Allocation**

The application uses:

```python
sock.bind(("0.0.0.0", 0))
port = sock.getsockname()[1]
```

The operating system automatically assigns an available port.

This avoids conflicts with other services running inside the Colab runtime.

**4. Google Colab Proxy**

The application uses:

```python
url = eval_js(
    f"google.colab.kernel.proxyPort({port})"
)
```

This invokes the Colab proxy mechanism to expose the locally running server to the browser.

**5. Embedded Application**

The application uses:

```python
output.serve_kernel_port_as_iframe(
    port,
    height=500
)
```

This displays the web application directly inside the notebook using an iframe.

---

# 4. Version 2: Google Cloud Shell

## Architecture

Google Cloud Shell provides a Linux-based computing environment with a terminal, shell utilities, Git, and Python.

Unlike Colab, the application runs as a standalone Python process.

Cloud Shell provides a Web Preview feature to expose the running application to the browser.

```text
          User Browser
               |
               |
               v
     Cloud Shell Web Preview
               |
               |
               v
       Python HTTP Server
          (Linux Runtime)
               |
               |
               v
        AgeCalculator
               |
               |
               v
         HTML Response
```

## How to Run

**Shortcut: Clone the GitHub repository and execute the application.**

### Step 1. Open Google Cloud Shell

https://shell.cloud.google.com/

Open the terminal.

### Step 2. Clone the GitHub repository

```bash
git clone https://github.com/priandoyo/agecalculator.git

cd agecalculator
```

### Step 3. Run the application

```bash
python3 app.py
```

Expected output:

```text
Hello World Age Calculator
Running on port: 8080
Press CTRL+C to stop the server
```

### Step 4. Access the application

In the Cloud Shell toolbar:

1. Click Web Preview.
2. Select Preview on port 8080.
3. The application opens in your browser.

### Updating the application

After the initial Git clone, you do not need to clone the repository again.

Simply execute:

```bash
cd agecalculator

git pull

python3 app.py
```

Stop the application using:

```text
CTRL+C
```

## Key Cloud Shell Technical Concepts

**1. Linux Process Execution**

The application runs directly as a Python process.

```bash
python3 app.py
```

Unlike the Colab implementation, there is no need to create a background thread.

**2. Fixed or Configurable Port**

The application uses:

```python
PORT = int(os.environ.get("PORT", 8080))
```

The default port is 8080.

You can also specify another port:

```bash
PORT=9000 python3 app.py
```

**3. Foreground Server Execution**

The application uses:

```python
server.serve_forever()
```

This keeps the Python process running and continuously listening for incoming HTTP requests.

The terminal remains occupied while the server is running.

**4. Cloud Shell Web Preview**

Cloud Shell provides its own Web Preview mechanism.

It forwards browser requests to the selected port inside the Cloud Shell environment.

Unlike Colab, the application itself does not need to generate a proxy URL or embed an iframe.

**5. Git Integration**

Cloud Shell supports normal Git operations.

```bash
git clone
git pull
git push
```

This allows developers to retrieve, update, and maintain application source code directly from a Linux terminal.

---

# 5. Google Colab vs Google Cloud Shell

Although both environments execute Python, they have different execution models and infrastructure integration.

## 5.1 Conceptual Differences

| Dimension | Google Colab | Google Cloud Shell |
|---|---|---|
| Primary purpose | Interactive Python notebooks | Linux development environment |
| Runtime | Managed notebook runtime | Linux shell environment |
| Execution model | Notebook cells | Operating system processes |
| Interface | Jupyter-style notebook | Linux terminal |
| Application execution | `%run app_colab.py` | `python3 app.py` |
| Server execution | Background thread | Foreground process |
| Port allocation | Dynamically assigned | 8080 by default |
| Browser access | Colab proxy | Web Preview |
| Embedded display | Notebook iframe | Separate browser preview |
| GitHub integration | Download raw Python file | Git clone / pull |
| Python dependencies | Colab environment | Python standard library |

## 5.2 Application Deployment Differences

The most important difference is how each environment manages the HTTP server and exposes it to the browser.

### Google Colab

Colab is designed around interactive notebook execution.

Its application implementation needs additional integration code:

- Threading to run the server without blocking the notebook.
- Socket to find an available port.
- Colab proxy to generate the browser-accessible URL.
- Iframe integration to display the application inside the notebook.
- Requests to perform HTTP testing.

### Google Cloud Shell

Cloud Shell is designed around Linux command execution.

Its application implementation is simpler:

- Start the Python application.
- Listen on a configured port.
- Keep the server process running.
- Use Cloud Shell Web Preview to access the application.
- Use curl to test HTTP responses.

The key point is that the application logic is essentially the same. The differences are primarily in the execution environment and deployment integration.

---

# 6. Key Technical Concepts

This project demonstrates several fundamental concepts in application development and infrastructure.

## 6.1 HTTP Server

Both applications use Python's built-in HTTP server.

```python
from http.server import BaseHTTPRequestHandler, HTTPServer
```

`HTTPServer` provides the network server, while `BaseHTTPRequestHandler` handles incoming HTTP requests.

The application implements:

```python
def do_GET(self):
```

This method processes HTTP GET requests.

## 6.2 HTTP Request and Response

When a browser accesses the application, it sends an HTTP request.

For example:

```text
http://localhost:8080/?name=Anjar&year=1982
```

The Python application extracts the query parameters:

```python
name = params.get("name", [""])[0]

birth_year = params.get("year", [""])[0]
```

Then calculates the age:

```python
age = current_year - year
```

The server returns the HTML response.

This is the fundamental request-response cycle of web applications.

## 6.3 Network Ports

Both applications listen on a TCP port.

A port identifies a communication endpoint on the host.

Examples:

| Port | Common Usage |
|---|---|
| 22 | SSH |
| 80 | HTTP |
| 443 | HTTPS |
| 3000 | Development web server |
| 5000 | Flask development server |
| 8080 | Alternative HTTP server |

Colab dynamically allocates its port, while Cloud Shell uses 8080 by default.

## 6.4 Application vs Infrastructure

An important lesson is that the application logic is separate from the infrastructure used to execute and expose it.

The application consists of:

- Python business logic.
- HTTP request handling.
- HTML generation.
- Age calculation.

The infrastructure integration consists of:

- Runtime environment.
- Process execution.
- Network port allocation.
- Proxying and browser access.

This distinction is fundamental to understanding application portability.

## 6.5 GitHub as Source Code Repository

GitHub stores the application source code.

Colab downloads the raw Python file:

```python
!wget https://raw.githubusercontent.com/priandoyo/agecalculator/main/app_colab.py
```

Cloud Shell clones the repository:

```bash
git clone https://github.com/priandoyo/agecalculator.git
```

The same repository can therefore support different execution environments.

---

# 7. Platform Engineering Learning Path

This experiment is the first step toward understanding platform engineering.

The same application can be developed, executed, and deployed in different environments.

| Stage | Technology | Learning Objective |
|---|---|---|
| 1 | Native Python HTTP Server | Understand HTTP and application logic |
| 2 | Google Colab | Understand notebook execution and proxying |
| 3 | Google Cloud Shell | Understand Linux processes and networking |
| 4 | Docker | Package applications into containers |
| 5 | Kubernetes | Deploy, manage, and orchestrate containers |
| 6 | Kubernetes Service | Expose applications through cluster networking |

### Next Experiment

The next step is to package this same Age Calculator application using Docker.

After that, deploy it using Kubernetes.

The objective is to understand how an application moves from a local Python process into a containerized workload managed by an orchestration platform.

---

# 8. Summary

This project demonstrates that a simple web application can run across different computing environments using the same core application logic.

**Google Colab** provides an interactive notebook environment, with additional mechanisms for running and exposing a web server.

**Google Cloud Shell** provides a Linux environment, where the application runs as a normal operating system process.

The most important lesson:

Application logic and its execution environment are two different things.

Understanding this separation is the foundation for learning application deployment, Docker, Kubernetes, and platform engineering.

---

**Repository:** https://github.com/priandoyo/agecalculator

**Technology:** Python, HTTP, HTML, Linux, Google Colab, Google Cloud Shell, GitHub.
