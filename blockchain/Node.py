import socket
import threading
import time
from .Blockchain import Blockchain
import json

class Node:
    def __init__(self, ip, port, node_id, peers=None):
        self.ip = ip
        self.port = port
        self.id = node_id
        self.blockchain = Blockchain()
        self.peers = peers if peers else []   # list of (ip, port)

        # listening socket
        self.listen_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.listen_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.listen_socket.bind((self.ip, self.port))

        # control flag
        self.running = False

    def start(self):
        """Start the node listener in a background thread"""
        self.running = True
        t = threading.Thread(target=self.listen_loop, daemon=True)
        t.start()
        print(f"[NODE {self.id}] running on {self.ip}:{self.port}")

    def listen_loop(self):
        self.listen_socket.listen()
        while self.running:
            try:
                conn, addr = self.listen_socket.accept()
                threading.Thread(
                    target=self.handle_connection, args=(conn, addr), daemon=True
                ).start()
            except OSError:
                break  # socket closed

    def handle_connection(self, conn, addr):
        with conn:
            while True:
                try:
                    data = conn.recv(1024)
                    if not data:
                        break
                    msg = data.decode("utf-8")
                    msg=json.loads(msg)
                    print(f"[NODE {self.id}] received from {addr}: {msg}")
                    # propagate to peers
                    self.propagate(msg, exclude=addr)
                except:
                    break

    def send(self, ip, port, msg):
        """Send message to a specific peer"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((ip, port))
            s.send(msg.encode("utf-8"))
            s.close()
        except Exception as e:
            print(f"[NODE {self.id}] send failed {ip}:{port} -> {e}")

    def propagate(self, msg, exclude=None):
        """Broadcast message to all peers except the sender"""
        for peer in self.peers:
            if peer != exclude:
                self.send(peer[0], peer[1], msg)

    def kill(self):
        """Stop the node"""
        self.running = False
        self.listen_socket.close()
        print(f"[NODE {self.id}] stopped")