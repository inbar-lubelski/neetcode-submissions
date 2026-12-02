class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if not s1 or not s2 or len(s1)>len(s2):
            return False
        s1_count = [0]*26
        curr = [0]*26

        for i in range(len(s1)):
            s1_count[ord(s1[i])-ord("a")] +=1
            curr[ord(s2[i])-ord("a")]+=1

        if s1_count == curr:
            return True
        l= 0
        for i in range(len(s1),len(s2)):
            idx= ord(s2[i])-ord("a")
            curr[idx]+=1
            l_idx = ord(s2[l])-ord("a")
            curr[l_idx]-=1
            l+=1
            if s1_count == curr:
                return True

        return False