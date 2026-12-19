# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        n1 , n2  = l1, l2
        val, carry , cur_sum= 0 , 0 , 0
        head = ListNode()
        node= head
        while n1 and n2:
            cur_sum= n1.val +n2.val + carry
            val = cur_sum %10
            carry  =  cur_sum // 10
            n1= n1.next
            n2= n2.next
            node.next= ListNode(val, None)
            node= node.next
        
        while n1:
            cur_sum= n1.val+ carry
            val = cur_sum %10
            carry  =  cur_sum // 10
            n1= n1.next
            node.next=ListNode(val, None)
            node= node.next
        
        while n2:
            cur_sum= n2.val + carry
            val = cur_sum %10
            carry  =  cur_sum // 10
            n2= n2.next
            node.next= ListNode(val, None)
            node= node.next

        while carry>0:
            node.next= ListNode(carry%10, None)
            node= node.next
            carry  =  carry // 10

            
            

        

        return head.next

        