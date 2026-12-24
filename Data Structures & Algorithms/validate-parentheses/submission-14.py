class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        punc = {")": "(", "}": "{", "]":"["}
        
        for char in s:
            if char in punc:
                if not stack or stack.pop() != punc[char]:
                    print(char)
                    return False
                continue
            stack.append(char)
        
        return not stack


            