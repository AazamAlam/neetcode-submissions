class Solution:
    def numDecodings(self, s: str) -> int:

        dp = [0] * (len(s))
        dp[0] = int(int(s[0]) > 0)
        
        if len(s) == 1:
            return dp[0]
        
        # 1 and 2 = 2 according to python
        # ensure that the first two digits are greater than or equal to 10
        dp[1] = int(int(s[0]) > 0 and int(s[1]) > 0) + int(10 <= 10 * int(s[0]) + int(s[1]) <= 26)

        if len(s) == 2:
            return dp[1]
        
        #number of decodings up to character i
        for i in range(2, len(s)):
            curr = 0
            if int(s[i]) > 0:
                curr += dp[i-1]
            
            if 10 <= int(s[i-1]) * 10 + int(s[i]) <= 26:
                curr += dp[i-2]
            
            dp[i] = curr
        
        print(dp)
        return dp[len(s) - 1]


# dp[i] = dp[i - 1] if s[i] is a proper alphadigit (1-9)
#           + dp[i - 2] if s[i-1]s[i] are a proper alphadigit (10-26)


        