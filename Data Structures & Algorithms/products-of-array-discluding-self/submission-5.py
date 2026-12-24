class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [1] + (len(nums) - 1) * [0] #10000
        suff = [0] * (len(nums) - 1) + [1] #00001
        for i in range(1, len(nums)):
            pref[i] = pref[i - 1] * nums[i-1]
            suff[len(nums) - i - 1] = suff[len(nums) - i] * nums[len(nums) - i]

        return [pref[i] * suff[i] for i in range(len(nums))]
            