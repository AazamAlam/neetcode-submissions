class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]

        r_subsets = self.subsets(nums[1:]);

        result = []
        for r in r_subsets:
            result.append([nums[0]] + r)
            result.append(r)
        
        return result