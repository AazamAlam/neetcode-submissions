class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        string = ""
        def dfs(i):
            phone = {2: "abc", 3: "def", 4: "ghi", 5: "jkl", 6:"mno", 7:"pqrs", 8: "tuv", 9:"wxyz"}
            nonlocal string
            if i == len(digits):
                if string != "": #don't add empty string (for 0 edge case)
                    res.append(string)
                return

            digit = int(digits[i]) #remember to check types of the key
            
            for char in phone[digit]:
                string += char
                dfs(i + 1)
                string = string[:-1] #backtrack
            
        dfs(0)
        return res
            
            