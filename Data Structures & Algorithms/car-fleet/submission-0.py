class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n=len(position)
        combined= [[position[i],speed[i]] for i in range (n)]
        sorted_combined=sorted(combined, reverse = True)
        res = 0
        max_time = 0
        for p,s in sorted_combined:
            #pos1+speed1*t=target 
            time = (target-p)/s
            if time>max_time:
                res+=1
                max_time = time
        return res


        