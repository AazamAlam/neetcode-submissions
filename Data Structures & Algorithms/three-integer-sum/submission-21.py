class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()

        for i in range(len(nums)):
            l = 0
            r = len(nums) - 1
            target = - nums[i]
            while (l < i and i < r):
                curr = nums[l] + nums[r]
                if curr == target:
                    res.add((nums[l], nums[i], nums[r]))
                    l += 1
                    r -= 1
                elif curr < target:
                    l += 1
                elif curr > target:
                    r -= 1
        
        return list(res)