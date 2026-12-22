class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def checkCap( cap):
            count=0
            d=days-1
            
            for w in weights:
                if count+w > cap:
                    d-=1
                    count=0               
                count+=w
            return d>=0
        l = max(weights)
        r = sum(weights)
        res = r
        while l<=r:
            cap = (l+r)//2
            if checkCap(cap):
                res= min(res, cap)
                r= cap-1
            else:
                l=cap+1
        return res


        
            

             