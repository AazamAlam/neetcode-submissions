class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        punc = {'}': '{', ')':'(', ']':'['}

        for char in list(s):
            if char in punc:
                if len(stack) == 0 or stack.pop() != punc[char]:
                    return False
            else:
                stack.append(char)
        
        return len(stack) == 0

