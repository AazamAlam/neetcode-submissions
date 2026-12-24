class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}

        for num in nums:
            frequency[num] = 1 + frequency.get(num, 0)
        
        answer = []
        items = sorted(frequency.items(), key = lambda item: item[1])
        itemsk = items[-k:]

        for item in itemsk:
            answer.append(item[0])

        return answer