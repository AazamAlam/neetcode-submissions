class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        #012345
        #123450
        #234501
        #345012
        #450123
        #501234

        while l < r:
            mid = (l + r) // 2

            if nums[l] <= nums[mid] and nums[mid] <= nums[r]: #012
                return nums[l]
            
            elif nums[mid] >= nums[r]: #120
                l = mid + 1
            elif nums[l] >= nums[mid]: #201
                r = mid
        
        return nums[l]