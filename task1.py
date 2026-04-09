class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def add_begin(head, value):
    new_node = Node(value)
    new_node.next = head
    return new_node