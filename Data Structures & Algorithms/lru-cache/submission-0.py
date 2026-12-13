
class Node:
    def __init__(self , key=0, val=0, nextNode=None, prev=None):
        self.key = key
        self.val = val
        self.nextNode= nextNode
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.keyMap={} #key:pointer
        self.head = Node()
        self.tail = Node()
        self.head.nextNode = self.tail
        self.tail.prev = self.head

    def _add_to_end(self, node: Node):
        prev_node = self.tail.prev
        prev_node.nextNode = node
        node.prev = prev_node
        node.nextNode = self.tail
        self.tail.prev = node    

    def remove(self, node:Node):
        node.prev.nextNode = node.nextNode
        node.nextNode.prev = node.prev

    def get(self, key: int) -> int:
        if key not in self.keyMap:
            return -1
        node= self.keyMap[key]
        self.remove(node)
        self._add_to_end(node)
        return node.val
 

    def put(self, key: int, value: int) -> None:
        if key in self.keyMap:
            node= self.keyMap[key]
            node.val= value
            self.remove(node)        
            
        else:
            node= Node(key, value)   
            self.keyMap[key]=node
            if len(self.keyMap)>self.capacity:
                self.keyMap.pop(self.head.nextNode.key)
                self.remove(self.head.nextNode)
                
        self._add_to_end(node)

        

        
        
