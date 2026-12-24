# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        start = head
        prev, curr = None, head
        res = []
        count = 0
        while True:
            res.append(start)
            count = 0
            dummy = start
            while dummy and count < k:
                count += 1
                dummy = dummy.next
                #print(count)
            
            if count != k:
                break

            count = 0
            while curr and count < k:
                temp = curr.next
                curr.next = prev
                prev, curr = curr, temp
                count += 1
                #print(count)
            start = curr
            res.append(prev)
            prev = None
        #print("reslen", len(res))
        for i in range(0, len(res) - 1, 2):
            #print(i)
            res[i].next = res[i+3] if i + 3 < len(res) else res[i+2]
        return res[1]

            