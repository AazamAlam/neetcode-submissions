# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None or head.next == None:
            return head
        
        curr = head
        currnext = head.next
        while currnext.next != None:
            temp = currnext.next
            currnext.next = curr
            curr = currnext
            currnext = temp
        currnext.next = curr
        head.next = None
    
        return currnext
        


            
            
