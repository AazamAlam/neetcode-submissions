class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastOcc = {}

        for i in range(len(s)):
            lastOcc[s[i]] = i

        #print(lastOcc)

        l = 0
        i = 0
        r = 0
        res = []
        for i in range(len(s)): #current character
            char = s[i]
            if lastOcc[char] > r:
                r = lastOcc[char] #extend window to include last occurence of this character
            
            if i == r: #reached end of window
                res.append(r - l + 1)
                l = r + 1
                r = l
        return res
            