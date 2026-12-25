class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.lru = ListNode(-1, -1)
        self.mru = ListNode(-1, -1)
        self.lru.next = self.mru
        self.mru.prev = self.lru

    def remove(self, node):
        prv = node.prev
        nxt = node.next
        prv.next = nxt
        nxt.prev = prv

    def insert(self, node):
        prv=self.mru.prev
        prv.next=node
        node.prev=prv
        node.next=self.mru
        self.mru.prev=node

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            del self.cache[key]
        self.cache[key] = ListNode(key, value)
        self.insert(self.cache[key])
        if len(self.cache) > self.capacity:
            del self.cache[self.lru.next.key]
            self.remove(self.lru.next)
