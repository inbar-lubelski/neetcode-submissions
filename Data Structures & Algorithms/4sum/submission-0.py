class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        n= len(nums)
        res=[]
        if n<4:
            return res
        nums.sort()
        for i in range(0,n-3): #[... n-4,n-3,n-2,n-1]
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i+1, n-2):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                l,r = j+1 , n-1
                to_find = target- nums[i]-nums[j] #target = a+b+c+d -> target-a-b
                while l<r:
                    curr_sum = nums[l] + nums[r]
                    if curr_sum == to_find:
                        res.append([nums[i], nums[j], nums[l], nums[r]])
                        l += 1
                        r -= 1
                        # דילוג על כפילויות עבור l ו-r
                        while l < r and nums[l] == nums[l - 1]:
                            l += 1
                        while l < r and nums[r] == nums[r + 1]:
                            r -= 1
                    elif curr_sum < to_find:
                        l += 1
                    else:
                        r -= 1
        return res
            
            
        