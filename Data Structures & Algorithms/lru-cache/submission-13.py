# Runtime Complexity: O(1)
# Space Complexity: O(n)

class LRUCache:
    class Node:
        def __init__(self, key=-1, val=-1, prev=None, next=None):
            self.key = key
            self.val = val
            self.next = next
            self.prev = prev


    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left = self.Node(-1, -1)
        self.right = self.Node(-1, -1)
        self.left.next = self.right
        self.right.prev = self.left
    
    def insert(self, node):
        prev = self.right.prev
        prev.next, node.prev = node, prev
        self.right.prev, node.next = node, self.right

    def remove(self, node):
        prev, next_node = node.prev, node.next
        prev.next, next_node.prev = next_node, prev

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return - 1
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            del self.cache[key]

        if len(self.cache) == self.capacity:
            del self.cache[self.left.next.key]
            self.remove(self.left.next)

        self.cache[key] = self.Node(key, value)
        self.insert(self.cache[key])