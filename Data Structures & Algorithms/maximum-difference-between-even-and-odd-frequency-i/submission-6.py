class Solution:
    def maxDifference(self, s: str) -> int:
        freq = {}

        for char in s:
            freq[char] = 1 + freq.get(char, 0)

        odd = 0
        even = float('inf')
        for key,val in freq.items():
            if val % 2 == 0:
                even = min(even, val)
            else:
                odd = max(odd, val)
        
        print(odd)
        print(even)
        return odd - even
