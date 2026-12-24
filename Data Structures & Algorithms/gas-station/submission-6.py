class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        surp = [g - c for g,c in zip(gas, cost)]
        #Kadence algorithm, find where the maximum subarray becomes positive
        
        #print(surp)
        

        if sum(surp) < 0: 
            return -1
        
        l = 0
        curSum = 0
        for r in range(len(surp)):
            curSum += surp[r]
            #print(curSum, l, r)
            if curSum < 0:
                l = r + 1
                curSum = 0
        
        return l
