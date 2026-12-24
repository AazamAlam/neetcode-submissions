class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dpl = [0] * (len(nums))
        dpr = [0] * (len(nums))

        curr1 = curr2 = 0
        for i in range(len(nums)):
            if i % k == 0:
                curr1 = - float('inf')
            if (len(nums) - i) % k == 0:
                curr2 = - float('inf')
            curr1 = max(curr1, nums[i])
            curr2 = max(curr2, nums[len(nums) - 1 - i])
            dpl[i] = curr1
            dpr[len(nums) - 1 - i] = curr2
        
        #print(dpl, dpr)
        output = []
        for i in range(len(nums) - k + 1):
            output.append(max(dpr[i], dpl[i + k - 1]))
        return output