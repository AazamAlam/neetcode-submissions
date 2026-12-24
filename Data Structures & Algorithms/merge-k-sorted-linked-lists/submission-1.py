# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = [] #minheap: value, list index
        left = len(lists)
        for i, l in enumerate(lists):
            if l:   
                heapq.heappush(heap, (l.val, i))
            else:
                left -= 1
        dummy = ListNode()
        curr = dummy
        while left:
            val, i = heapq.heappop(heap)
            curr.next = ListNode(val, None)
            lists[i] = lists[i].next
            if lists[i]:
                heapq.heappush(heap, (lists[i].val, i))
            else:
                left -= 1
            curr = curr.next
        
        return dummy.next
        