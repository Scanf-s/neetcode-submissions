class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self._prev = None
        self._next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.storage: dict[int, Node] = {}
        self.max_capacity: int = capacity
        self.current_capacity: int = 0

        self.head: Node = Node(key=-1, value=-1)
        self.tail: Node = Node(key=-1, value=-1)
        self.head._next = self.tail
        self.tail._prev = self.head

    def update(self, node: Node):
        self.tail._prev._next = node
        node._prev = self.tail._prev
        node._next = self.tail
        self.tail._prev = node
    
    def unlink(self, node: Node):
        node._prev._next = node._next
        node._next._prev = node._prev

    def get(self, key: int) -> int:
        item: Node = self.storage.get(key, None)
        if item:
            self.unlink(item)
            self.update(item)
            return item.value

        return -1

    def put(self, key: int, value: int) -> None:
        already_exist: Node = self.storage.get(key, None)
        if already_exist:
            already_exist.value = value
            self.unlink(already_exist)
            self.update(already_exist)
            return

        new_node: Node = Node(key=key, value=value)
        if self.current_capacity + 1 > self.max_capacity:
            to_remove: Node = self.head._next
            self.unlink(to_remove)
            self.current_capacity -= 1
            del self.storage[to_remove.key]
        
        self.storage[key] = new_node
        self.current_capacity += 1
        self.update(new_node)
        return
