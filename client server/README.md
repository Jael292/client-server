# Simple Client-Server Application

## Project Description
This project demonstrates a simple client-server application using Python sockets. The client and server communicate over TCP on the localhost (127.0.0.1) using port 5000.

## Requirements
- Python 3.x

## Files
- server.py - Starts the server and waits for client connections.
- client.py - Connects to the server and sends messages.
- README.md - Project documentation.

## How to Run

### Step 1: Start the Server
Open a terminal in the project folder and run:

```bash
python server.py
```

### Step 2: Start the Client
Open a second terminal in the same project folder and run:

```bash
python client.py
```

## Communication
The client sends messages to the server using TCP sockets. The server receives each message, displays it, and sends a reply back to the client. Communication takes place over the localhost address (127.0.0.1).

## Layered Architecture

Client Application
        ↓
TCP Socket Layer
        ↓
IP Layer (127.0.0.1)
        ↓
Server Application

## Sample Output

Client:
You: Hello Server

Server:
Client: Hello Server

Server Reply:
Hello Client

Client:
Server: Hello Client