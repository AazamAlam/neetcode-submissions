class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        #check for each char, place each word from the wordDict and see if it matches, if it does check whether the string before it could be made, and etc. Start with empty string for simple base case.
        dp = [False] * (len(s) + 1)
        dp[0] = True #possible to make an empty string

        for i in range(1,len(s) + 1):
            for word in wordDict:
                if i - len(word) >= 0:
                    dp[i] = dp[i] or (dp[i - len(word)] == True and s[i - len(word):i] == word)
                    #print(i, dp[i])

        return dp[len(s)]
                    