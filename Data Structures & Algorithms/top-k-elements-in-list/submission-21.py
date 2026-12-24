class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}

        for num in nums:
            frequency[num] = 1 + frequency.get(num, 0)
        
        freqlist = [[] for i in range(len(nums)+1)] 
        for num, freq in frequency.items():
            freqlist[freq].append(num)

        res = []

        for i in range(len(nums),-1,-1):
            res = res + freqlist[i] 
            if len(res) == k:
                return res