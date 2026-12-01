# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return head

        list_len: int = 0
        cur: Optional[ListNode] = head
        while cur:
            cur = cur.next
            list_len += 1

        to_move: int = list_len - n
        prev = head
        cur = head
        while to_move > 0:
            prev = cur
            cur = cur.next
            to_move -= 1
        if prev == cur:
            head = head.next
        else:
            prev.next = cur.next
        return head
