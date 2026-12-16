class TimeMap:

    def __init__(self):
        self.keyMap = {}
        
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keyMap:
            self.keyMap[key]=[]
        self.keyMap[key].append([timestamp,value])
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keyMap:
            return ""
        l,r= 0 , len(self.keyMap[key])-1
        lst = self.keyMap[key]
        while l<r:
            mid= (l+r+1)//2
            if lst[mid][0]==timestamp:
                return lst[mid][1]
            if lst[mid][0]>timestamp:
                r=mid-1
            else:
                l=mid
        if timestamp<lst[l][0]:
            return ""
        return lst[l][1]
        
