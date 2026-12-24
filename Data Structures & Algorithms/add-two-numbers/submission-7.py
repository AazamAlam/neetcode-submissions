# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #two pass solution

        curr1 = l1
        curr2 = l2
        dummy = ListNode()
        curr = dummy
        carry = 0

        while curr1 or curr2:
            temp = ListNode()

            if not curr1:
                temp.val = curr2.val + carry
                curr2 = curr2.next
            elif not curr2:
                temp.val = curr1.val + carry
                curr1 = curr1.next
            else:
                temp.val = curr1.val + curr2.val + carry
                curr1 = curr1.next
                curr2 = curr2.next
            
            print(temp.val)

            if temp.val >= 10:
                carry = 1
                temp.val = temp.val % 10
            else:
                carry = 0
            
            curr.next = temp
            curr = temp
        
        if carry == 1: curr.next = ListNode(1, None)

        return dummy.next
        