class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        start = 0
        end = 0
        best = 0
        freq = {}

        while end < len(s):
            freq[s[end]] = 1 + freq.get(s[end], 0)
            maxfreq = max(freq.values())

            if (end - start + 1) - maxfreq > k:
                freq[s[start]] -= 1
                start += 1
            
            best = max(best, end - start + 1)
            end += 1

        return best