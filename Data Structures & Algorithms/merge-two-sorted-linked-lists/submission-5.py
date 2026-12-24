# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1
        curr2 = list2
        dummy = ListNode(0, None)
        answer = dummy
        
        while(curr1 and curr2):
            if (curr1.val < curr2.val):
                answer.next = curr1
                curr1 = curr1.next
            else:
                answer.next = curr2
                curr2 = curr2.next
            
            answer = answer.next
        
        if curr1:
            answer.next = curr1
        
        if curr2:
            answer.next = curr2
        return dummy.next