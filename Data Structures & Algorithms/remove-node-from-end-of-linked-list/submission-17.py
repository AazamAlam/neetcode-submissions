# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            return None
        dummy = ListNode(0, head)
        curr = dummy
        lead = head

        for _ in range(n):
            lead = lead.next

        while lead:
            curr, lead = curr.next, lead.next
        
        
        #if curr == dummy: instead of returning head we can return head.next (which resolves this issue)
            #return head.next
        curr.next = curr.next.next
        return dummy.next