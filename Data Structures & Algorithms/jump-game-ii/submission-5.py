class Solution:
    def jump(self, nums: List[int]) -> int:
        count = limit = next_limit = 0 #number of steps
        for i in range(0, len(nums) - 1): # stop before reaching end (count will already be incremented)
            next_limit = max(nums[i] + i, next_limit) #max_reach
            if i == limit: #set yourself to max_reach once done with this jump
                limit = next_limit
                count += 1
        return count