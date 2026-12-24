class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = Counter(t)

        l = 0
        while l < len(s) and s[l] not in target:
            l += 1
        
        if l == len(s):
            return ""
        
        freq = defaultdict(int)
        count = len(target) #unique letter
        r = l
        matched = set()

        while r < len(s):
            c = s[r]
            if c in target:
                freq[c] += 1
                if freq[c] >= target[c]:
                    matched.add(c)
            if len(matched) == len(target):
                break
            r += 1
        if r == len(s):
            return ""
        # s[l:r + 1] represents first shortest valid substring
        best = s[l:r + 1]
        print(best)
        #print(best)
        while r < len(s):
            best = s[l: r + 1] if len(best) > r - l + 1 else best
            remove = s[l] #delete the first significant character
            freq[remove] -= 1
            l += 1
            while l < len(s) and s[l] not in target:
                l += 1
            
            if freq[remove] >= target[remove]:
                continue
            
            r += 1 #find the next occurence of removal
            while r < len(s):
                freq[s[r]] += 1
                if s[r] == remove:
                    break
                r += 1
            print(best)
        
        return best
            




        