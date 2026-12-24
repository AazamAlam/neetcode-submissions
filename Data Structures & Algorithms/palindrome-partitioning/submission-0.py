class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        #index of the string, current palindrome, all palindromes found
        def dfs(i, curr, pals):
            if i >= len(s):
                if not curr:
                    res.append(pals.copy())
                return

            curr = curr + s[i]

            if curr == curr[::-1]: #add the current palindrome string
                dfs(i + 1, "", pals + [curr])
            
            dfs(i + 1, curr, pals)
        
        dfs(0, "", [])
        return res

#in this question preferred to utilize parameters than non local variables to store and pass information between each level in the backtracking tree
#benefit less: backtracking, aka popping and stuff