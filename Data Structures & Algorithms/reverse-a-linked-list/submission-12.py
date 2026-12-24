# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #if recursion is allowed
        if (not head):
            return None
        if head.next == None:
            return head #/curr
        
        curr = head
        temp = head.next
        
        curr.next = None

        while temp.next != None:
            temp2 = temp.next
            temp.next = curr #flips pointer
            curr = temp
            temp = temp2
        
        temp.next = curr

        return temp