class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftproduct = [1] * len(nums) #represent products of all numbers to the left
        rightproduct = [1] * len(nums) #represents products of all numbers to the right
        answer = [1] * len(nums)

        for i in range(1, len(nums)):
            leftproduct[i] = leftproduct[i - 1] * nums[i - 1]
        
        for j in range(len(nums) - 2, -1, -1):
            rightproduct[j] = rightproduct[j + 1] * nums[j + 1]
        
        for k in range(1, len(nums)-1):
            answer[k] = leftproduct[k] * rightproduct[k]
        
        answer[0] = rightproduct[0]
        answer[-1] = leftproduct[-1]
        #probably easier to merge and maintain a single array

        return answer