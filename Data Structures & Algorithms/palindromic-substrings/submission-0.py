class Solution:
    def countSubstrings(self, s: str) -> int:
        #2d dp

        dp = [[1] * len(s) for i in range(len(s))]
        total = 0

        for j in range(len(s)):
            for i in range(j):
                dp[i][j] = int(s[i] == s[j] and dp[i+1][j-1])
                total += dp[i][j]
        
        return total + len(s) #no need to update diagonal entries, but still palindromes
        