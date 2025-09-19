import socket
import threading
import json

class NetworkPeer:
    def __init__(self, host, port, on_message=None):
        # Set up network peer with host and port
        self.host = host
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.connections = []
        self.running = False
        self.on_message = on_message

    def start_server(self):
        # Start listening for connections
        self.sock.bind((self.host, self.port))
        self.sock.listen(5)
        self.running = True
        threading.Thread(target=self.accept_connections, daemon=True).start()

    def accept_connections(self):
        # Accept new connections from other peers
        while self.running:
            try:
                conn, addr = self.sock.accept()
                self.connections.append(conn)
                threading.Thread(target=self.handle_client, args=(conn,), daemon=True).start()
            except Exception as e:
                print(f"Accept error: {e}")

    def handle_client(self, conn):
        # Handle messages from a connected peer
        while self.running:
            try:
                data = conn.recv(4096)
                if not data:
                    break
                message = json.loads(data.decode())
                print(f"Received: {message}")
                if self.on_message:
                    self.on_message(message)
            except Exception as e:
                print(f"Receive error: {e}")
                break
        conn.close()

    def connect_to_peer(self, peer_host, peer_port):
        # Connect to another peer
        peer_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        peer_sock.connect((peer_host, peer_port))
        self.connections.append(peer_sock)
        threading.Thread(target=self.handle_client, args=(peer_sock,), daemon=True).start()

    def send_message(self, message):
        # Send a message to all connected peers
        data = json.dumps(message).encode()
        for conn in self.connections:
            try:
                conn.sendall(data)
            except Exception as e:
                print(f"Send error: {e}")

    def stop(self):
        # Stop the server and close all connections
        self.running = False
        self.sock.close()
        for conn in self.connections:
            try:
                conn.close()
            except:
                pass