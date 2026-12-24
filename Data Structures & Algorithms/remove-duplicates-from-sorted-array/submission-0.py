class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        unique = set()
        res = []
        for num in nums:
            if num not in unique:
                res.append(num)
                unique.add(num)
        
        for i in range(len(res)):
            nums[i] = res[i]
            
        return len(res)
