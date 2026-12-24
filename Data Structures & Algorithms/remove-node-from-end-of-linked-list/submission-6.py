# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        count = 0
        
        while curr:
            curr = curr.next
            count += 1
        
        index = count - n
        print(index)

        curr = head
        if index == 0: return curr.next
        
        print(curr.val)
        for i in range(index - 1): #stop one before
            curr = curr.next
        
        temp = curr.next.next
        curr.next = temp
        return head
        
