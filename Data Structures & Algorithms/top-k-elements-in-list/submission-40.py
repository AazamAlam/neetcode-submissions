class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #with my new found knowledge this must be a maxheap/pq
        freqmap = {}
        h = []

        for num in nums:
            freqmap[num] = 1 + freqmap.get(num, 0)

        for num, freq in freqmap.items():
            heapq.heappush(h, (-freq, num))

        result = []
        for i in range(k):
            freq, num = heapq.heappop(h)
            result.append(num)

        return result