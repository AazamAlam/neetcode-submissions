"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        #interleaving
        if not head:
            return None
        dummy = Node(0, None, None)
        curr, curr2 = head, dummy

        while curr:
            dummy.next = curr
            temp = curr.next
            dummy.next.next = Node(curr.val, None, None)
            dummy.next.next.next = temp
            curr = curr.next.next
        
        #interleaved array following curr.next
        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next #interleaving property
            curr = curr.next.next
        
        curr = head.next
        while curr.next:
            curr.next = curr.next.next #unweaving
            curr = curr.next
        
        return head.next
        

