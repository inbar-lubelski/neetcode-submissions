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
        if not head:
            return None
        node= head
        map_node ={}
        last_node = None
        while node:
            new_node= Node(node.val,None , None)
            if last_node:
                last_node.next= new_node
            map_node[node]= new_node
            last_node= new_node
            node= node.next
        node= head
        while node:
            new_node = map_node[node]
            rand = node.random
            if rand:
                new_node.random= map_node[rand]
            node= node.next
            
        return map_node[head]
        