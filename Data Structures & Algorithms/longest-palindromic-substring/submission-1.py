class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return 0

        res=""
        n= len(s)
        max_len= 0
        for i in range(n):
            l,r =i,i
            while r<n and l>=0 and s[l]==s[r]:
                if max_len<(r-l+1):
                    max_len= r-l+1
                    res= s[l:r+1]
                l-=1
                r+=1

        
        for i in range(n-1):
            l,r= i, i+1
            while r<n and l>=0 and s[l]==s[r]:
                if (r-l+1)>max_len:
                    max_len= (r-l+1)
                    res= s[l:r+1]
                l-=1
                r+=1
        return res



        