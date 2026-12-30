class Solution:
    def longestConsecutive(self, nums:list[int])->int:
        if not nums:
            return 0
        
        rangeMap = {}
        
        for n in nums:
            if n in rangeMap:
                continue
            if n-1 in rangeMap:
                if (n+1) in rangeMap:
                    left = rangeMap[n - 1]
                    right = rangeMap[n + 1]
                    new_val = left + right + 1
                    rangeMap[n - left] = new_val
                    rangeMap[n + right] = new_val
                    rangeMap[n] = new_val
                else:
                    new_val = rangeMap[n-1]+1
                    rangeMap[n-rangeMap[n-1]]= new_val
                    rangeMap[n-1] = new_val
                    rangeMap[n]= new_val
            elif (n+1) in rangeMap:
                    new_val = rangeMap[n+1]+1
                    rangeMap[n+rangeMap[n+1]]= new_val
                    rangeMap[n+1] = new_val
                    rangeMap[n]= new_val
            else: rangeMap[n] = 1        
        return max(rangeMap.values())  
        