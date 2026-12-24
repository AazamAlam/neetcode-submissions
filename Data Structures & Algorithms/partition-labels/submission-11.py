class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        #uses size variable for optimization
        lastOcc = {}

        for i, c in enumerate(s):
            lastOcc[c] = i

        #print(lastOcc)

        size = end = 0
        res = []
        for i, char in enumerate(s): #current character
            size += 1
            end = max(end, lastOcc[char])
            
            if i == end: #reached end of window
                res.append(size)
                size = 0 #end will get updated in next iter (no need to zero)
        return res
            