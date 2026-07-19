class Node:
    """A node in a doubly linked list."""

    def __init__(self, value):
        self.value = value
        self.previous = None
        self.next = None


class LinkedList:
    """A doubly linked list with O(1) insertion and removal operations."""

    def __init__(self):
        self.head = None
        self.tail = None

    def push_head(self, value):
        """Add a value to the start of the list and return its node handle."""
        node = Node(value)
        node.next = self.head

        if self.head is None:
            self.tail = node
        else:
            self.head.previous = node

        self.head = node
        return node

    def pop_tail(self):
        """Remove and return the value at the end of the list."""
        if self.tail is None:
            return None

        tail = self.tail
        self.remove(tail)
        return tail.value

    def remove(self, node):
        """Remove a node returned by push_head from the list."""
        if node.previous is None:
            self.head = node.next
        else:
            node.previous.next = node.next

        if node.next is None:
            self.tail = node.previous
        else:
            node.next.previous = node.previous

        node.previous = None
        node.next = None
