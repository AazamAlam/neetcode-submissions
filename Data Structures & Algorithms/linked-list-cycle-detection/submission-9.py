# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next: return False

        print("yay")

        slow = head
        fast = head.next

        while fast and fast.next:
            if slow == fast:
                return True
                print("wow")
                print(slow.val)
                print(fast.val)
            slow = slow.next
            print("blach")
            fast = fast.next.next
        
        return False