class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        subset = []
        def dfs(i):
            if len(nums) <= i: #can use subset size to compare as well
                res.append(subset.copy())
                return 
            
            subset.append(nums[i]) #include the number
            dfs(i + 1)

            subset.pop() #exclude the number
            dfs(i + 1)

        dfs(0)
        return res
                