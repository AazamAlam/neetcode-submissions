class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = {}
        b = {}

        for i in s:
            if i not in a:
                a[i] = 0
            a[i] = a[i] + 1
        
        for j in t:
            if j not in b:
                b[j] = 0
            b[j] = b[j] + 1
        
        return a == b