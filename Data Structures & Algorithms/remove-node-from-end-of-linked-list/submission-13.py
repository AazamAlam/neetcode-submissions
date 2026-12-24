# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = lead = head

        for i in range(n + 1):
            if not lead.next and i != n:
                return head.next
            lead = lead.next

        while lead:
            curr, lead = curr.next, lead.next
        
        curr.next = curr.next.next

        return head

        