class Solution:
    def canSortArray(self, nums: List[int]) -> bool:
        base = nums.copy()
        base.sort()

        def helper(num):
            string = format(num, 'b')
            return string.count("1")
        
        while (nums != base):
            for i in range(len(nums) - 1):
                if (nums[i] > nums[i + 1]):
                    if helper(nums[i]) != helper(nums[i+1]):
                        return False
                    
                    temp = nums[i]
                    nums[i] = nums[i + 1]
                    nums[i + 1] = temp
        return True
