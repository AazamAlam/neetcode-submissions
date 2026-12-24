class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while (l <= r):
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid
            
            if nums[l] <= nums[mid]: #left sorted #< doesn't work think of (3,1)
                if target < nums[l] or target > nums[mid]:
                    l = mid + 1
                else:
                    r = mid - 1
            else: #right sorted
                if target < nums[mid] or target > nums[r]: #not in right
                    r = mid - 1
                else:
                    l = mid + 1
            
        return -1
            
