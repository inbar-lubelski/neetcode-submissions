class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums)<=2:
            return max(nums)
        first,sec = 0,0
        for n in nums:
            temp =max(first+n , sec)
            first= sec
            sec= temp
        return sec

        