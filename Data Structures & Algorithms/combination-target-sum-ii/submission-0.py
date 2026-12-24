class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        print(candidates)
        res = []
        combo = []
        total = 0

        def dfs(i):
            nonlocal total
            if total == target:
                res.append(combo.copy())
                return
            
            if i >= len(candidates) or total > target:
                return
            
            combo.append(candidates[i])
            total += candidates[i]
            dfs(i + 1)

            #assume ordering property and if not using first, not use all
            total -= combo.pop()
            while(i + 1 < len(candidates) and candidates[i + 1] == candidates[i]): #transitivity property
                i += 1
            dfs(i + 1)
        
        dfs(0)
        return res
