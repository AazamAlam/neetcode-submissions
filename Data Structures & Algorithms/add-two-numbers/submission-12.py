# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, None)
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            if not l1 and not l2:
                curr.next = ListNode(1, None)
                break
            elif l1 == None:
                digit = l2.val + carry
                l2 = l2.next
            elif l2 == None:
                digit = l1.val + carry
                l1 = l1.next
            else:
                digit = l1.val + l2.val + carry
                l1, l2 = l1.next, l2.next
            carry = digit // 10
            digit = digit % 10
            curr.next = ListNode(digit, None)
            curr = curr.next
        
        return dummy.next