# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        groupprev = dummy

        while True:
            curr = groupprev
            for _ in range(k):
                curr = curr.next
                if not curr:
                    return dummy.next
            kth = curr
            prev, curr = kth.next, groupprev.next

            for _ in range(k):
                temp = curr.next
                curr.next = prev
                prev, curr = curr, temp
            
            tail = groupprev.next #old head becomes tail
            groupprev.next = kth
            groupprev = tail
        
        return dummy.next
            
