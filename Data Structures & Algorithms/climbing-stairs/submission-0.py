#DP
class Solution:
    def climbStairs(self, n: int) -> int:
        val , lastVal = 1, 1
        for i in range(n-1):
            temp= val
            val = lastVal+val
            lastVal= temp
        return val
        