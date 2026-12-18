class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count=0
        max_seen = 0
        for n in nums:
            if count==0:
                max_seen = n
            count+= (1 if n==max_seen else -1)

        return max_seen
        



        