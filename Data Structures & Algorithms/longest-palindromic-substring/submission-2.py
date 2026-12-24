class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = [0] * len(s)

        dp[0] = 1

        for i in range(1, len(s)): #longest palindrome that ends at i
            maximum = 0
            for j in range(i):
                if (s[j:i + 1] == s[j:i+1][::-1]):
                    maximum = max(i - j + 1, maximum)
            
            dp[i] = max(maximum, dp[i - 1])
        
        #print(dp)
        #traverse backwards
        length = dp[len(s) - 1]
        i = 0
        while dp[i] != length:
            i += 1
        
        return s[i - length + 1: i + 1]
        