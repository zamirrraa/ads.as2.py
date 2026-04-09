class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def remove_last(head):
    if head is None:
        return None

    if head.next is None:
        return None

    current = head
    while current.next.next:
        current = current.next

    current.next = None
    return head