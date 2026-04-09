class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def remove_value(head, value):
    if head is None:
        return None

    if head.data == value:
        return head.next

    current = head
    while current.next:
        if current.next.data == value:
            current.next = current.next.next
            break
        current = current.next

    return head