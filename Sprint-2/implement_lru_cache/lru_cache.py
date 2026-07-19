class _Node:
    """A key-value entry in the cache's usage-order linked list."""

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.previous = None
        self.next = None


class LruCache:
    """A fixed-size least-recently-used cache."""

    def __init__(self, limit):
        if limit <= 0:
            raise ValueError("Cache limit must be greater than zero")

        self.limit = limit
        self._entries = {}

        self._least_recent = _Node()
        self._most_recent = _Node()
        self._least_recent.next = self._most_recent
        self._most_recent.previous = self._least_recent

    def get(self, key):
        """Return a cached value and mark its entry as recently used."""
        node = self._entries.get(key)
        if node is None:
            return None

        self._move_to_most_recent(node)
        return node.value

    def set(self, key, value):
        """Set a value, marking it as used and evicting the LRU if needed."""
        node = self._entries.get(key)

        if node is not None:
            node.value = value
            self._move_to_most_recent(node)
            return

        node = _Node(key, value)
        self._entries[key] = node
        self._add_as_most_recent(node)

        if len(self._entries) > self.limit:
            self._evict_least_recent()

    def _move_to_most_recent(self, node):
        self._remove_node(node)
        self._add_as_most_recent(node)

    def _add_as_most_recent(self, node):
        previous_most_recent = self._most_recent.previous

        previous_most_recent.next = node
        node.previous = previous_most_recent
        node.next = self._most_recent
        self._most_recent.previous = node

    def _remove_node(self, node):
        node.previous.next = node.next
        node.next.previous = node.previous

    def _evict_least_recent(self):
        node = self._least_recent.next
        self._remove_node(node)
        del self._entries[node.key]
