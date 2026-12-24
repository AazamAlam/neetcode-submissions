class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        bestlength = 0;

        for num in numbers:
            length = 1
            if num - 1 not in numbers:
                while num + length in numbers:
                    length += 1
                    # no point in removing num + length or num, mess up for loop
                bestlength = max(bestlength, length)
        
        return bestlength
