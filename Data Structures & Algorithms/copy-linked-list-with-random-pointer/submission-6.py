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
        nodes = {} #mapping from real node to copied node
        dummy = Node(0, None, None)
        curr, curr2 = head, dummy

        while curr:
            curr2.next = Node(curr.val, None, None)
            curr2 = curr2.next

            nodes[curr] = curr2

            curr = curr.next

        curr, curr2 = head, dummy.next
        while curr:
            if curr.random != None:
                #print(curr.val, nodes[curr.random], my[nodes[curr.random]].val)
                curr2.random = nodes[curr.random]
            curr, curr2 = curr.next, curr2.next

        return dummy.next