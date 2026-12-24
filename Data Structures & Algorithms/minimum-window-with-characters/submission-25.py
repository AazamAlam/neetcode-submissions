class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = Counter(t)
        freq = {x: 0 for x in target.keys()}
        matched = set()
        l = 0
        best = [-1, float('inf')]
        #print(freq)
        for r, c in enumerate(s):
            if c in target:
                freq[c] += 1
                if freq[c] >= target[c]:
                    matched.add(c)
            
            while len(matched) == len(target):
                #print(l, r)
                best = [l, r] if best[1] - best[0] > r - l else best
                # length = min(r - l + 1, length)
                if s[l] in target:
                    freq[s[l]] -= 1
                    if freq[s[l]] < target[s[l]]:
                        matched.remove(s[l]) #no longer meet condition, breaks from loop
                l += 1
                
        return s[best[0]: best[1] + 1] if best != [-1, float('inf')] else ""
            