# Runtime Complexity: O(1)
# Space Complexity: O(n)

class LRUCache:

    class Node:
        def __init__(self, key, value):
            self.key = key
            self.value = value
            self.prev, self.next_node = None, None

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left, self.right = self.Node(0, 0), self.Node(0, 0)
        self.left.next_node, self.right.prev = self.right, self.left

    def remove(self, node):
        node.prev.next_node, node.next_node.prev = node.next_node, node.prev

    def insert(self, node):
        prev = self.right.prev
        self.right.prev, node.next_node = node, self.right
        prev.next_node, node.prev = node, prev

    def get(self, key: int) -> int:
        if not key in self.cache:
            return -1
        self.remove(self.cache[key])
        self.insert(self.cache[key])
        return self.cache[key].value

    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            self.remove(self.cache[key])
            del self.cache[key]
        
        if len(self.cache) == self.capacity:
            node = self.left.next_node
            self.remove(node)
            del self.cache[node.key]
        
        self.cache[key] = self.Node(key, value)
        self.insert(self.cache[key])
            