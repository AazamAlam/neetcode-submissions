class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        nums.sort()
        for i in range(len(nums)):
            target = - nums[i]
            l = 0
            r = len(nums) - 1

            while l < i and i < r:
                total = nums[l] + nums[r]

                if total > target:
                    r -= 1
                elif total < target:
                    l += 1
                else:
                    res.add((nums[l], nums[i], nums[r]))
                    l += 1
                    r -= 1

        answer = []
        for item in res:
            answer.append(list(item))
        
        return answer
