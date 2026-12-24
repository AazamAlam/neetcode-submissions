class Solution:
    def climbStairs(self, n: int) -> int:
        #dynamic programming is the idea of trading space complexity with time complexity
        if n <= 2:
            return n
        
        stairs = [0] * (n + 1)
        stairs[1] = 1
        stairs[2] = 2 #base cases

        for i in range(3, len(stairs)):
            stairs[i] = stairs[i - 1] + stairs[i - 2]
        
        return stairs[n]

