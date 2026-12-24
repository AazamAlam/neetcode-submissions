class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = nums[0], nums[nums[0]]

        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        #print(slow)
        slow2 = 0

        while slow != slow2 and slow != 0:
            slow = nums[slow]
            slow2 = nums[slow2]
        #print(slow)
        return slow