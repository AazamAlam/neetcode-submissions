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

            #entire array is fully arranged
            if nums[l] <= nums[r]: #012
                return nums[l]
            
            #left size is arranged
            if nums[mid] >= nums[l]: #120
                l = mid + 1
            #right side is arranged (with the misrotation)
            else: #201
                r = mid
        
        return nums[l]