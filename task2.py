class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def add_end(head, value):
    new_node = Node(value)

    if head is None:
        return new_node

    current = head
    while current.next:
        current = current.next

    current.next = new_node
    return head