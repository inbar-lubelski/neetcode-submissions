class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res=[]
        count1, count2 = 0,0
        val1 , val2 = None, None
        for n in nums:
            if n==val1:
                count1+=1
            elif n==val2:
                count2+=1
            elif count1==0:
                count1, val1 = 1, n
            elif count2==0:
                count2 , val2 = 1, n
            else:
                count1-=1
                count2-=1
        

        threshold = len(nums) // 3
        res = []
        for cand in (val1, val2):
            if cand is not None and nums.count(cand) > threshold:
                res.append(cand)

        return res




        