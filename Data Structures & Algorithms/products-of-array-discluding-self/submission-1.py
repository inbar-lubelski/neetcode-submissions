class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        suff_mult=1
        pre_mult=1
        res=[1]* len(nums)
        n=len(nums)
        for i in range(1,n):
            pre_mult *=nums[i-1]
            res[i]= pre_mult
        pre_mult=1
        for i in range(n-2,-1,-1):
            pre_mult*= nums [i+1]
            res[i]*= pre_mult
        return res
            
            




        


        