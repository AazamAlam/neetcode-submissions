# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        start, dummy, prev, curr = head, head, None, head
        res = []
        count = 0

        while True:
            res.append(start)

            count = 0
            while dummy and count < k:
                count += 1
                dummy = dummy.next
            if count != k:
                break

            for _ in range(k):
                temp = curr.next
                curr.next = prev
                prev, curr = curr, temp
            
            start = curr = dummy
            res.append(prev)
            prev = None
        
        for i in range(0, len(res) - 1, 2):
            res[i].next = res[i+3] if i + 3 < len(res) else res[i+2]
        
        return res[1]

            