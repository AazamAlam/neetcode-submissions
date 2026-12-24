# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next

        curr = head
        count = 0
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            count += 1

        prev, curr = None, slow.next
        slow.next = None
        #print("Slow.val", slow.val)
        while curr:
            temp = curr.next
            curr.next = prev
            prev, curr = curr, temp
        #print(prev.val, prev.next.val)
        i = 0
        list1, list2, dummy = head, prev, ListNode()
        #print(list1.val, list2.val)
        curr = dummy
        while list1 or list2:
            if i % 2 == 0:
                #print(list1.val)
                curr.next = list1
                list1 = list1.next
            else:
                #print(list2.val)
                curr.next = list2
                list2 = list2.next
            curr = curr.next
            i+= 1
            

        