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
        
        newhead = Node(0)
        tempnewhead=newhead
        tempoldhead = head
        old_to_new = {}

        while tempoldhead:

            tempnewhead.next = Node(tempoldhead.val)
            old_to_new[tempoldhead]=tempnewhead.next
            tempoldhead=tempoldhead.next
            tempnewhead=tempnewhead.next
        
        tempoldhead=head
        tempnewhead=newhead.next

        while tempoldhead:
            if tempoldhead.random:
                tempnewhead.random = old_to_new[tempoldhead.random]
            tempoldhead=tempoldhead.next
            tempnewhead=tempnewhead.next
        return newhead.next













