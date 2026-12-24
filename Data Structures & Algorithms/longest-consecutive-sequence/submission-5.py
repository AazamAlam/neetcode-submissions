class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set()
        best = 0

        #brute force 1: create a set of all the nums, for each num see if the next num is iside, and the num after etc (On^2)
        #brute force: order it O(nlogn), find runs in parallel (Onlogn)
        #array (memory constraints ?)

        for num in nums:
            numbers.add(num)

        while (numbers):
            num = numbers.pop()
            right = num
            left = num

            while (right + 1) in numbers:
                numbers.remove(right + 1)
                right += 1
            
            while (left - 1) in numbers:
                numbers.remove(left - 1)
                left -= 1
            
            best = max(best, right - left + 1)
        
        return best
                
