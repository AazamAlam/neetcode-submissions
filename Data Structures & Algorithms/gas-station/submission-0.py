class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        surp = [g - c for g,c in zip(gas, cost)]
        surp = surp * 2
        # -1-1-1-1-1 -1 -1 4 -2 5
        l = 0
        curSum = 0
        for i in range(len(surp)):
            num = surp[i]
            if curSum < 0:
                l = i
                curSum = 0
            
            curSum += num
        
        return l if l < len(gas) else -1
