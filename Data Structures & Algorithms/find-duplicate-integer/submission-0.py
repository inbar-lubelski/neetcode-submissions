class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        if len(nums)<=2:
            return nums[0]
        slow, fast = 0,0
        while True:          
            fast = nums[nums[fast]]
            slow= nums[slow]
            if slow==fast:
                break
        pointer = 0

        while True:
            slow= nums[slow]
            pointer = nums[pointer]
            if pointer==slow:
                return slow




        