"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head

        storage: dict['Optional[Node]', 'Optional[Node]'] = {}
        new_head: 'Optional[Node]' = None
        cur: 'Optional[Node]' = head
        while cur:
            new_node: 'Optional[Node]' = Node(cur.val, None, None)
            if not new_head:
                new_head = new_node
            storage[cur] = new_node
            cur = cur.next
        
        for old_node, new_node in storage.items():
            if not old_node.next:
                new_node.next = None
            else:
                new_node.next = storage[old_node.next]
            if not old_node.random:
                new_node.random = None
            else:
                new_node.random = storage[old_node.random]
        
        return new_head