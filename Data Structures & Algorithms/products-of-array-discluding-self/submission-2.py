class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        zeros = -1

        res = [0] * len(nums)

        for i in range(len(nums)):
            if nums[i] == 0:
                if zeros != -1:
                    return res
                zeros = i
            else:
                total *= nums[i]
        
        if zeros != -1:
            res[zeros] = total
            return res
        else:
            for i in range(len(nums)):
                res[i] = int(total/nums[i])
        
        return res