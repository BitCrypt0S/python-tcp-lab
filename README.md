# Python TCP Client-Server Lab

## Overview

A simple TCP client-server laboratory developed in Python to explore networking and cybersecurity fundamentals through practical exercises.

## Objectives

- Understand TCP/IP communication.
- Explore Python socket programming.
- Understand client-server architecture.
- Learn basic multithreading concepts.
- Strengthen networking knowledge for cybersecurity.

## Technologies

- Python 3
- Socket
- Threading
- TCP/IP

## Project Structure

```text
python-tcp-lab/
├── client_tcp.py
├── server_tcp.py
├── README.md
├── LICENSE
└── .gitignore
```

- **client_tcp.py:** TCP client responsible for sending messages.
- **server_tcp.py:** Multithreaded TCP server responsible for handling connections.

## How to Run

Requirements: Python 3.

Start the server in the first terminal:

```bash
python server_tcp.py
```

Start the client in a second terminal:

```bash
python client_tcp.py
```

## How It Works

1. The server listens for incoming TCP connections.
2. The client establishes a connection.
3. The client sends a message to the server.
4. The server receives the message.
5. The server returns an ACK response.

## Cybersecurity Context

This project explores fundamental networking concepts relevant to Blue Team operations, network security, and traffic analysis.

It was developed as part of my continuous learning in cybersecurity and Python programming.

## Execution Example

The following screenshot demonstrates TCP
communication between the client and server
in a local laboratory environment.

- Server listening on 127.0.0.1:9998.
- Client sending a request.
- Server receiving data.
- Client receiving an ACK response.

![TCP Connection Test](tcp_connection_test.png)

## Future Improvements

- Connection logging.
- Exception handling.
- Network traffic analysis with Wireshark.

## Disclaimer

This project is intended for educational purposes and controlled laboratory environments only.

## License

This project is licensed under the MIT License.
