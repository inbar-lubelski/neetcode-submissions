class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        #[2 2 2 1 2]    
        l,r= 0,len(nums)-1 
        while l<len(nums) and nums[l]==0 :
            l+=1
        while r>=0 and nums[r]==2 :
            r-=1
        cur = l
        while l<=r and cur<=r:
            if nums[cur]==0:
                nums[l],nums[cur] = nums[cur], nums[l]
                l+=1
                cur+=1
            elif nums[cur]==2:
                nums[r],nums[cur]=nums[cur],nums[r]
                r-=1
            else:
                cur+=1



        