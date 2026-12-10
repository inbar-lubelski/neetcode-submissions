class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0]=='0':
            return 0
        # opMin2 = dp[0] 
        # opMin1 = dp[1]
        opMin1, opMin2 = 1 ,1
        for i in range(1,len(s)):
            temp=0
            if 1<=int(s[i])<=9:
                temp+=opMin1
            if 10<=int(s[i-1:i+1])<=26:
                temp+=opMin2
            opMin2= opMin1
            opMin1=temp
        return opMin1
            
        