class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1

            if freq[num] > 1:
                return num