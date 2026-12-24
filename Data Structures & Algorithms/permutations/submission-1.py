class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []
        remaining = nums.copy()

        def dfs(i):
            if i == len(nums):
                res.append(perm.copy())
            
            #print(remaining)

            for j in range(len(remaining)):
                # add one of remaining number into your permutation
                perm.append(remaining[j])
                remaining.pop(j)
                dfs(i + 1)

                # put it back into remaining and delete from permutation when backtracing
                remaining.insert(j, perm.pop())

        dfs(0)
        return res