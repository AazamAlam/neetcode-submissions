class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            m = (l+r)//2
            print(m)

            if nums[m] == target: return m

            if nums[m] <= nums[r]: #right is sorted
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
            elif nums[m] >= nums[l]: #left is sorted
                if nums[l] <= target < nums[m]: #target within left
                    r = m - 1
                else:
                    l = m + 1
        
        return -1
            