class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def sort_list(head):
    sorted_head = None

    current = head
    while current:
        next_node = current.next

        if sorted_head is None or current.data < sorted_head.data:
            current.next = sorted_head
            sorted_head = current
        else:
            temp = sorted_head
            while temp.next and temp.next.data < current.data:
                temp = temp.next

            current.next = temp.next
            temp.next = current

        current = next_node

    return sorted_head