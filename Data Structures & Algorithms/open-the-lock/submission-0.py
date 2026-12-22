class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        res=0 
        visited = set(deadends)
        if target == "0000":
            return 0
        if target in visited or "0000" in visited:
            return -1
        stack = collections.deque(["0000"])
        visited.add("0000")
        while stack:
            res+=1
            for _ in range(len(stack)):
                cur= stack.popleft()
                for i in range(4):
                    chars = list(cur)
                    chars[i]= str((int(chars[i]) + 1) % 10)
                    st = "".join(chars)
                    if "0"<=st[i]<="9" and st not in visited:
                        if st == target:
                            return res
                        stack.append(st)
                        visited.add(st)
                    chars = list(cur)
                    chars[i]=str((int(chars[i]) - 1) % 10)
                    st = "".join(chars)
                    if "0"<=st[i]<="9" and st not in visited:
                        if st == target:
                            return res
                        stack.append(st)
                        visited.add(st)

        return -1

