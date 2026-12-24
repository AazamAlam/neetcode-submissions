class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = Counter(t)
        occs = defaultdict(list) #each letter mapped to index of occurences

        for i, char in enumerate(s):
            if char in target:
                occs[char].append(i)
        
        l = r = 0
        for letter in target:
            if (target[letter] - 1) >= len(occs[letter]):
                return ""
            l = min(l, occs[letter][0]) #finds the left and right endpoint of the first window
            r = max(r, occs[letter][target[letter] - 1]) #use min and max to greedily pick from the occurences
        
        best = s[l:r + 1]
        freq = Counter(best)
        #print(best)
        #print(target)

        while l < len(s) and r < len(s):
            #print(best, l, r, s[l: r + 1], freq)
            best = s[l:r+1] if len(best) > r-l+1 else best
            remove = s[l]
            l += 1
            while l < len(s) and s[l] not in target:
                freq[s[l]] -= 1
                l += 1
            
            freq[remove] -= 1
            if freq[remove] >= target[remove]:
                continue
            
            newR = -1
            
            for num in occs[remove]:
                if num > r:
                    newR = num
                    break
            for char in s[r+1:newR + 1]:
                freq[char] += 1
            if newR == -1:
                return best
            r = newR
        return best


        
        
