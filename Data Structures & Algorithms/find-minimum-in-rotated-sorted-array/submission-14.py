class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)

        left = 0
        right = n - 1
        ref = nums[0]
        
        while left < right:
            index = (left + right) // 2
            print(nums[index])
            if nums[index] > nums[right]:
                print("left cut")
                left = index + 1
            else:
                print("right cut")
                right = index
        return min(nums[left], nums[0])