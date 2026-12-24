class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        pos = {}
        for i in range(len(s)):
            if s[i] in pos:
                pos[s[i]] = pos[s[i]][0], i
            else:
                pos[s[i]] = (i, i)
        
        intervals = list(pos.values())
        #print(pos) #intervals of first and last occurrences
        #Merge intervals

        #intervals.sort() #probably sorted
        #print(intervals)
        res = [intervals[0]]
        output = [intervals[0][1] - intervals[0][0] + 1]
        for i in intervals[1:]:
            a, b = i[0], i[1]

            if a < res[-1][1]: #overlapping
                c, d = res.pop()
                a, b = min(a, c), max(b, d)
                output.pop() #invalidated with new merged interval
            
            
            output.append(b - a + 1)
            res.append((a, b))
        
        return output


