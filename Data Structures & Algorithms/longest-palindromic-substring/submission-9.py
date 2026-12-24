class Solution:
    def longestPalindrome(self, s: str) -> str:
        #This problem becomes faster with 2D dynamic programming, each entry in the table represents whether s[i:j] is a true palindrome and not. Thus the update rule becomes s[i] == s[j] and dp[i+1][j-1]. We traverse accordingly (going in order of j), and exploiting the i < j property. 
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