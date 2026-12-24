class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        l = 0
        while (l + len(needle) <= len(haystack)):
            if haystack[l: l + len(needle)] == needle:
                return l
            l+=1
        
        return -1