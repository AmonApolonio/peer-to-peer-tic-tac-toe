# Peer-to-Peer Tic-Tac-Toe

## Overview

This project is a **Peer-to-Peer Tic-Tac-Toe Game** with real-time networking capabilities. The software enables two players to play tic-tac-toe over a local network using a peer-to-peer architecture with TCP sockets. I developed this application to learn network programming concepts, socket communication, and GUI development using **Tkinter** and **Python's threading** capabilities. The main purpose is to explore real-time communication between applications and understand how to build responsive networked games that can handle concurrent connections and message passing.

To use the software, run the batch file `run_peers.bat` which automatically starts two instances - one as the host (Player X) and another that connects to it (Player O). Alternatively, you can manually start the first peer with `python main.py` and the second peer with `python main.py --connect 127.0.0.1:5000`.

## Software Demo Video

[Software Demo Video](https://www.youtube.com/watch?v=aGChbZwgKf4)

## Network Communication

Peer-to-peer: each instance listens (server socket) and can connect to peers.

- Protocol: TCP  
- Default port: 5000 (configurable)  
- Testing Setup: To simplify testing without requiring two different machines or virtual machines, the application is designed to run both peers on the same local machine using the same IP address (127.0.0.1) but different port configurations

Messages are JSON over TCP. Examples:

Move:
```json
{
  "type": "move",
  "position": ["row", "col"],
  "player": "X"
}
```

Restart:
```json
{"type": "restart"}
```

## Development Environment

### Tools & Libraries

- **Tkinter** (for GUI development)
- **Socket** (for network communication)
- **Threading** (for concurrent connection handling)
- **Argparse** (for command-line argument parsing)

## Useful Websites

- [Python Socket Programming](https://docs.python.org/3/library/socket.html) – Official Python socket documentation
- [Tkinter Documentation](https://docs.python.org/3/library/tkinter.html) – For GUI development reference
- [Threading in Python](https://docs.python.org/3/library/threading.html) – For concurrent programming
- [Real Python Networking](https://realpython.com/python-sockets/) – Helpful socket programming tutorials

## Future Work

- **Enhanced Error Handling**: Improve network error handling and connection recovery mechanisms
- **Game History**: Add functionality to save and replay previous games
- **Network Discovery**: Implement automatic peer discovery on local network
- **Game Statistics**: Track wins, losses, and draws across sessions

## Documentation

[Project Requirements](documentation/requirements.md) – Detailed list of project requirements and deliverables.