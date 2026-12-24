# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #can be done with reverse list
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        list2 = self.reverseList(slow.next)
        slow.next = None

        list1 = head
        dummy = ListNode(0, None)

        while (list1 and list2):
            dummy.next = list1
            list1 = list1.next
            dummy = dummy.next

            dummy.next = list2
            list2 = list2.next
            dummy = dummy.next

        dummy.next = list1 #for odd number of nodes list1 still has a leftover
        head = dummy.next

    def reverseList(self, head: Optional[ListNode]) -> ListNode:
        prev, curr = None, head

        while (curr):
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev