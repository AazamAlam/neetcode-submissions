class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] #(temp, index)
        res = [0] * len(temperatures)
        
        for i in range(len(temperatures)):
            temp = temperatures[i]

            while stack and temp > stack[-1][0]:
                _, index = stack.pop()
                res[index] = i - index
            
            stack.append((temp, i))

        return res
            
                
                