class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        index = (left + right)//2

        while left <= right:
            if nums[index] == target:
                return index
            elif nums[index] < target:
                left = index + 1
                
            elif nums[index] > target:
                right = index - 1
            
            index = (left + right) // 2
        
        return -1
