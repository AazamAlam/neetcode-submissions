class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        start = 0
        end = len(s1) - 1
        freq1 = defaultdict(int)
        freq2 = defaultdict(int)

        for letter in s1:
            freq1[letter] += 1
        
        for letter in s2[:len(s1)]:
            freq2[letter] += 1
        
        while end < len(s2):
            print(freq2, start, end)
            if freq1 == freq2:
                return True
            
            # increment the start and remove the first letter
            freq2[s2[start]] -= 1
            if freq2[s2[start]] == 0:
                del freq2[s2[start]]
            start += 1
            
            # inrement the end and add the new letter into window
            end += 1
            if end < len(s2):
                freq2[s2[end]] += 1
        
        return False
