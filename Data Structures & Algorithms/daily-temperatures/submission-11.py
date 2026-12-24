class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] #(index, temp)
        res = [0] * len(temperatures)

        for i in range(len(temperatures)):
            temp = temperatures[i]

            while stack and temp > stack[-1][1]: #temperature is indeed greater
                index, _ = stack.pop()
                res[index] = i - index
        
            stack.append((i, temp))
        
        return res

