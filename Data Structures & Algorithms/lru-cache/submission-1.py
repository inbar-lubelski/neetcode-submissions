class ListNode:
    def __init__(self, key:int, val:int , prev=None , nxt= None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = nxt
        
class LRUCache:
    def __init__(self, cap: int):
        self.cap= cap
        self.head = ListNode(0 ,0 ,None , None)
        self.tail = self.head
        self.nodeMap = {}
    
    def move(self, node:ListNode)-> None:
        if node is self.tail:
            return 
        cur= node
        cur.prev.next= cur.next
        cur.next.prev = cur.prev
        self.tail.next = cur
        cur.prev = self.tail
        cur.next= None
        self.tail = cur
        
        
    def get(self, key :int)->int:
        if key not in self.nodeMap:   #head ... prev cur next ... tail
            return -1
        cur = self.nodeMap[key]
        self.move(cur)
        return cur.val
        
    def put(self, key: int , value:int)->None:
        if self.cap<=0:
            return 
        if key not in self.nodeMap:
            cur = ListNode(key , value, self.tail , None)
            self.tail.next=cur
            self.tail= cur
            self.nodeMap[key]=cur

            if self.cap<len(self.nodeMap):
                key_to_delete = self.head.next.key
                self.head.next = self.head.next.next
                self.head.next.prev = self.head
                self.nodeMap.pop(key_to_delete)
        else:
            cur= self.nodeMap[key]
            cur.val = value
            self.move(cur)
        
            
             