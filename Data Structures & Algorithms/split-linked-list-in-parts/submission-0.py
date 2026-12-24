# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def splitListToParts(self, head: Optional[ListNode], k: int) -> List[Optional[ListNode]]:
        curr = head
        total = 0

        while curr is not None:
            curr = curr.next
            total += 1
        
        length = total // k
        extras = total % k
        print(length, extras)

        prev = None
        curr = head
        count = 0
        res = []
        
        for j in range(extras):
            res.append(curr)
            for i in range(length + 1):
                prev = curr
                curr = curr.next
            
            prev.next = None
        
        #print(prev.val)
        #print(curr.val)

        for j in range(k - extras):
            res.append(curr)
            for i in range(length):
                prev = curr
                if curr.next:
                    curr = curr.next
            
            if prev:
                prev.next = None
            #print(prev.val, curr.val)
        
        return res
                
