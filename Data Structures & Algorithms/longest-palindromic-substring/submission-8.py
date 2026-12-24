class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = [[1] * len(s) for i in range(len(s))]
        best = 0
        curr = s[0]
        for j in range(len(s)):
            for i in range(j):
                #print(i, j, s[i] == s[j], dp[i+1][j-1])
                dp[i][j] = int(s[i] == s[j] and dp[i + 1][j -1])
                if (dp[i][j] == 1 and j - i + 1 > best):
                    curr = s[i:j + 1]
                    best = j - i + 1
                #print(i, j, dp[i][j])
        
        #print(best)
        return curr