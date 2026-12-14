# Python Multithreaded Port Scanner

A Python-based TCP port scanner that uses socket programming and multithreading to identify open ports on a target host. This project demonstrates fundamental concepts of network reconnaissance, TCP connections, and concurrent programming.

## Overview

Port scanning is a basic network reconnaissance technique used to identify services that may be listening on a target system. This project implements a simple multithreaded scanner to check port availability efficiently.

## Features

- **TCP Port Scanning:** Checks TCP ports on a specified target host.
- **Multithreading:** Uses concurrent execution to scan multiple ports.
- **Open Port Detection:** Identifies ports that accept TCP connections.
- **Configurable Port Range:** Supports scanning selected port ranges, depending on the implementation.
- **Timeout Handling:** Uses connection timeouts to avoid waiting indefinitely for responses.

## Technologies Used

- Python 3
- Socket Programming
- Threading / Multithreading
- TCP/IP Networking

## How It Works

1. Takes a target host and port range as input.
2. Attempts TCP connections to the selected ports.
3. Uses multiple threads to perform connection attempts concurrently.
4. Identifies ports where TCP connections are successful.
5. Displays the scan results.

## Getting Started

### Prerequisites

- Python 3 installed on your system.
- Git installed to clone the repository.

### Installation

Clone the repository:

```bash
git clone https://github.com/code-with-bharat/Python-Multithreaded-Port-Scanner.git
```

Move into the project directory:

```bash
cd Python-Multithreaded-Port-Scanner
```

### Usage

Run the Python script using the filename present in the repository:

```bash
python3 <script_name>.py
```

Follow the program's prompts or input requirements to provide the target host and port range.

> Replace `<script_name>.py` with the actual Python filename in your repository.

## Learning Outcomes

- Understanding TCP connection establishment.
- Learning socket programming in Python.
- Applying multithreading to I/O-bound tasks.
- Understanding the role of open ports in network reconnaissance.
- Handling connection timeouts and scanning results.

## Ethical Use Disclaimer

This project is developed for educational purposes and authorized network testing only.

Only scan systems that you own or have explicit permission to test. Do not use this tool against unauthorized hosts or networks.

## Author

**Bharat Kumar Choudhary**

[GitHub Profile](https://github.com/code-with-bharat)
