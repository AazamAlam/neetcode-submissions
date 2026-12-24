class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        inc = nums[1] >= nums[0]
        for i in range(1, len(nums)):
            if inc and nums[i] >= nums[i-1]:
                continue
            elif not inc and nums[i] <= nums[i-1]:
                continue
            return False

        return True