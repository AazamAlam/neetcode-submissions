class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        freq = {};
        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        
        for freq in freq.values():
            if freq % 2 == 1:
                return False

        return True