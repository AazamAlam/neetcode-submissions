class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        freq1 = defaultdict(int)
        freq2 = defaultdict(int)

        for i in range(len(s1)):
            freq1[s1[i]] += 1
            freq2[s2[i]] += 1

        r = len(s1)
        while freq1 != freq2 and r < len(s2):
            print(freq1, freq2)
            freq2[s2[r - len(s1)]] -= 1
            if freq2[s2[r-len(s1)]] == 0:
                #del freq2[s2[r-len(s1)]]
                freq2.pop(s2[r-len(s1)])
            freq2[s2[r]] += 1
            r += 1
        
        return freq1 == freq2