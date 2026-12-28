# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None
        dummy = ListNode(0,head)
        cur = dummy
        for _ in range(n):
            cur= cur.next
            if not cur:
                return None
        left = dummy
        while cur.next :
            left= left.next
            cur = cur.next
        left.next = left.next.next
        return dummy.next

        