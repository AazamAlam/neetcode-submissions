class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero_index = -1

        for i in range(len(nums)):
            if nums[i] == 0:
                if zero_index != -1:
                    return [0] * len(nums)
                zero_index = i
            else:
                product *= nums[i]
        
        result = [0] * len(nums)

        if zero_index != -1:
            result[zero_index] = product
            return result
        
        for i in range(len(nums)):
            result[i] = product//nums[i]
        
        return result
            