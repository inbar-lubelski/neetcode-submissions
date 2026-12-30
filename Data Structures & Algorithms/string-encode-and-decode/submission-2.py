class Solution:

    def encode(self, strs: List[str]) -> str:
        res=[]
        for st in strs:
            res.append(str(len(st)))
            res.append("#")
            res.append(st)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i<len(s):
            length=[]
            while i<len(s) and s[i]!="#"  :
                length.append(s[i])
                i+=1
            int_length = int("".join(length))
            i+=1
            word=[]
            for _ in range(int_length):
                word.append(s[i])
                i+=1
            st_word = "".join(word)
            res.append(st_word)
        return res


