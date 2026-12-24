class Solution:
    def isValid(self, s: str) -> bool:
        punc = {')': '(', '}':'{', ']':'['}
        stack = []
        for char in s:
            if char in punc:
                if stack and stack[-1] == punc[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        
        return len(stack) == 0