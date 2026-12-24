class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = [0] * len(nums);
        total = 0
        for r in range(len(nums)):
            total += nums[r]
            self.nums[r] = total
        print(self.nums)

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.nums[right]
        return self.nums[right] - self.nums[left - 1]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)