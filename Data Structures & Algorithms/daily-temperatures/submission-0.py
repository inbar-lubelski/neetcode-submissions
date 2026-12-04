class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if not temperatures :
            return []
        stack = []  #(temp,idx)
        res = [0]*len(temperatures)
        for idx,temp in enumerate(temperatures):
            while stack and stack[-1][0]<temp:
                cur_temp, cur_idx= stack.pop()
                res[cur_idx]= idx-cur_idx
            stack.append((temperatures[idx],idx))
        return res



            


        