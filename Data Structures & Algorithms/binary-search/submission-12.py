class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while (l <= r):
            mid = (l + r) // 2
            print(nums[mid])
            if (nums[mid] == target):
                return mid
            
            elif (nums[mid] < target):
                l = mid + 1
            
            elif (target < nums[mid]):
                r = mid - 1
        
        return -1