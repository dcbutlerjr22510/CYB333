# CYB333 Midterm

## Project Overview

This part of the repository contains two main components for the midterm:

1. **TCP Client-Server Communication** - This is a interactive client and server scripts that utilize simple echo-style communication over a local TCP socket.
2. **Authorized Port Scanner** - This is a basic TCP port scanner that is restricted to a small number of authorized ports.

---

## Files

| File | Description |
|------|-------------|
| `Server.py` | TCP echo server that listens on `127.0.0.1:65432` |
| `Client.py` | Interactive TCP client that connects to the server |
| `PortScanner.py` | Port scanner limited to authorized hosts only |

---

## 1. Client-Server Communication

### How to Run

**Terminal 1 - Start the server**
```bash
python Server.py
```

**Terminal 2 - Start the client**
```bash
python Client.py
```

### Features

- Server binds to 127.0.0.1:65432 and accepts a single client connection
- Clients send messages; server replies with an acknowledgement
- Type exit in the client to disconnect
- Contains proper error handling for connection refused, timeouts, and keyboard interrupts
- Uses context managers (with statements) for automatic resource cleanup

## 2. Port Scanner

### How to Run

```bash
python PortScanner.py
```
You will be prompted for the following information:
  - Target host
  - Starting point
  - Ending point

### Authorized Targets

The scanner **only** allows for the following hosts (based on legality and ethical concerns):
  - 127.0.0.1
  - localhost
  - scanme.nmap.org

Any other target is rejected with a security error.

### Features

- Resolves hostnames to IPv4 addresses
- Scans a user-specified port range
- Identifies open ports and attempts to map them to common service names
- Short connection timeout (0.5s) to keep the scan responsive and free up resources
- Displays start time and a summary of open ports found

## Requirements

- Python 3.6+
- No external packages required (only uses standard libraries)

## Notes

- The client and server must be run on the same machine as they communicate over localhost
- Always ensure that you have explicit permission before scanning any system.  The port scanner is intentionally restricted to authorized targets only.


