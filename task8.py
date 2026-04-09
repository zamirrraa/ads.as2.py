class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def combine(head1, head2):
    if head1 is None:
        return head2

    current = head1
    while current.next:
        current = current.next

    current.next = head2
    return head1