import socket as sc
from .Node import Node


class NodeMaster:
    def __init__(self):
        self.node_book = {}  # node_id -> (ip, port)

    def get_id(self, ip, port):
        for node_id, (node_ip, node_port) in self.node_book.items():
            if node_ip == ip and node_port == port:
                return node_id
        return None

    def get_ip_port(self, node_id):
        return self.node_book.get(node_id)

    def add_node(self, node):
        self.node_book[node.id] = (node.ip, node.port)

    def get_nodes(self):
        return self.node_book

    def get_last_node_id(self):
        return max(self.node_book.keys()) if self.node_book else 0

    def generate_node(self, ip, port):
        node_id = self.get_last_node_id() + 1
        n = Node(ip, port, node_id)
        self.add_node(n)
        return n
