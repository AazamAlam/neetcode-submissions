class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqmap = {}

        for num in nums:
            freqmap[num] = 1 + freqmap.get(num, 0)

        #frequencies = [[]] * (len(nums) + 1)
        frequencies = [[] for _ in range(len(nums) + 1)]
        
        for num, freq in freqmap.items():
            frequencies[freq].append(num)

        result = []
        for i in range(len(nums), -1, -1):
            for num in frequencies[i]:
                result += [num]

                if (len(result) == k):
                    return result