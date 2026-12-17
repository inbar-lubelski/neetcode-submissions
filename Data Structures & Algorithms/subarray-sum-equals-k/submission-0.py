class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_map={0:1}  #{prefix sum: count}
        total=0
        cur_sum=0 
        for n in nums:
            cur_sum+=n  #cur_sum- target =k
            target = cur_sum-k
            if target in prefix_map:
                total+= prefix_map[target]
            if cur_sum not in prefix_map:
                prefix_map[cur_sum]=0
            prefix_map[cur_sum]+=1
        return total