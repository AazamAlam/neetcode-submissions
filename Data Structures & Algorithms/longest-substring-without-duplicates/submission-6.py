class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start = 0
        end = 0
        letters = set()
        longest = 0

        while end < len(s):
            if s[end] in letters:
                letters.remove(s[start])
                start += 1
                print("yes")
            else:
                longest = max(longest, end - start + 1)
                letters.add(s[end])
                end += 1
                print("no")
        
        return longest