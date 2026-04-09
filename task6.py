class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insert_pos(head, value, pos):
    new_node = Node(value)

    if pos == 0:
        new_node.next = head
        return new_node

    current = head
    for i in range(pos - 1):
        if current is None:
            return head
        current = current.next

    new_node.next = current.next
    current.next = new_node
    return head