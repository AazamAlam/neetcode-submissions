class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #Brute force: for each integer traverse through entire list to find the earliest temperature increase

        stack = [] #(index, temp)
        ans = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while stack:
                if temperatures[i] > stack[-1][1]:
                    index,_ = stack.pop()
                    ans[index] = i - index
                else:
                    break
            
            stack.append((i, temperatures[i]))
        
        return ans
