class Solution:
    def rob(self, nums: List[int]) -> int:
        n= len(nums)
        if n==2:
            return max(nums)
        if n==1:
            return nums[0]
        nums_from_start = nums[:n-1]
        nums_from_sec= nums[1:]
        st1 ,st2 = 0 ,0
        sec1, sec2 = 0,0
        for i in range(n-1):
            temp_st= max(st1+nums_from_start[i],st2)
            st1=st2
            st2= temp_st
            temp_st= max(sec1+nums_from_sec[i],sec2)
            sec1=sec2
            sec2= temp_st
        return max(st2,sec2)



        