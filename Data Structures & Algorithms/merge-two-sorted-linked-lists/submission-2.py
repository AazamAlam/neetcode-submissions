# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1
        curr2 = list2
        dummy = ListNode()
        curr = dummy

        while curr1 and curr2:
            temp = ListNode(0, None)

            if curr1.val < curr2.val:
                temp.val = curr1.val
                curr1 = curr1.next
            else:
                temp.val = curr2.val
                curr2 = curr2.next
            
            curr.next = temp
            curr = temp
        
        if curr1: curr.next = curr1
        elif curr2: curr.next = curr2

        return dummy.next
            


