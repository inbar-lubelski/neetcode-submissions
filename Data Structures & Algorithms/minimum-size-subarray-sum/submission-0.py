class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        right , cur , min_len = 0 , 0 , float('inf') 
        for i in range(len(nums)):
            
            while cur < target and right<len(nums):
                cur+=nums[right]
                right+=1
            if cur>= target:
                min_len = min(min_len , right-i)
                cur-=nums[i]    
            
        return 0 if min_len==float('inf') else min_len
                



        