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
        nodes = {} #mapping from node to position in linked list
        my = [] #contains all nodes for quick indexing
        curr = head
        dummy = Node(0, None, None)
        curr2 = dummy
        count = 0

        while curr:
            curr2.next = Node(curr.val, None, None)
            curr2 = curr2.next

            nodes[curr] = count
            my.append(curr2)

            curr = curr.next
            count += 1

        curr, curr2 = head, dummy.next
        while curr:
            if curr.random != None:
                #print(curr.val, nodes[curr.random], my[nodes[curr.random]].val)
                curr2.random = my[nodes[curr.random]]
            curr, curr2 = curr.next, curr2.next

        return dummy.next