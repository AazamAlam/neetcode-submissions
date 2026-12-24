class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        string = ""
        def dfs(left, right):
            nonlocal string
            if left == 0 and right == 0:
                res.append(string)
            
            if left != 0:
                string += "("
                left -= 1
                print(left, right, string)
                dfs(left, right)
                left += 1
                string = string[:-1]

            if right > left:
                string += ")"
                right -= 1
                print(left, right , string)
                dfs(left, right)
                right += 1
                string = string[:-1]
        
        dfs(n,n)
        return res

            
