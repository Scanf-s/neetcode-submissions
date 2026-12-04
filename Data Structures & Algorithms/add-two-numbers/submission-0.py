# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from collections import deque
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        d_str1: deque = deque()
        d_str2: deque = deque()
        cur1: Optional[ListNode] = l1
        cur2: Optional[ListNode] = l2
        while cur1:
            d_str1.append(str(cur1.val))
            cur1 = cur1.next
        while cur2:
            d_str2.append(str(cur2.val))
            cur2 = cur2.next

        str1: str = ""
        while d_str1:
            str1 += d_str1.pop()
        
        str2: str = ""
        while d_str2:
            str2 += d_str2.pop()

        total: str = str(int(str1) + int(str2))
        new_head: ListNode = None
        cur: ListNode = None
        for i in range(len(total) - 1, -1, -1):
            if not new_head:
                new_head = ListNode(int(total[i]))
                cur = new_head
            else:
                cur.next = ListNode(int(total[i]))
                cur = cur.next
        return new_head