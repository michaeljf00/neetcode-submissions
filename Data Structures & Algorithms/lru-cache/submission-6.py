# Runtime Complexity: O(n)
# Space Complexity: O(n)

class LRUCache:

    class Node:
        def __init__(self, key, value, next_node=None):
            self.key = key
            self.value = value
            self.next_node = next_node

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = None

    def get(self, key: int) -> int:
        prev = None
        curr = self.cache
        while curr:
            if curr.key == key:
                if prev:
                    prev.next_node = curr.next_node
                    curr.next_node = self.cache
                    self.cache = curr
                return curr.value
            prev = curr
            curr = curr.next_node
        return -1

    def put(self, key: int, value: int) -> None:
        length = 0

        curr = self.cache
        prev = None
        while curr:
            if curr.key == key:
                curr.value = value
                if prev:
                    prev.next_node = curr.next_node
                    curr.next_node = self.cache
                    self.cache = curr
                return
            if curr.next_node:
                prev = curr
            curr = curr.next_node
            length += 1

        if length == self.capacity:
            if prev:
                prev.next_node = None
            else:
                self.cache = None

        self.cache = self.Node(key, value, self.cache)
            