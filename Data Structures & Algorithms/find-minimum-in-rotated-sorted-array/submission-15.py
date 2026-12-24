class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)

        left = 0
        right = n - 1
        ref = nums[0]
        
        while left < right:
            index = (left + right) // 2

            if nums[index] > nums[right]:
                left = index + 1
            
            else:
                right = index
            
        return nums[left]