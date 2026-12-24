class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == "+":
                op2 = stack.pop()
                op1 = stack.pop()
                res = int(op1) + int(op2)
                stack.append(res)
            elif token == "*":
                op2 = stack.pop()
                op1 = stack.pop()
                res = int(op1) * int(op2)
                stack.append(res)
            elif token == "/":
                op2 = stack.pop()
                op1 = stack.pop()
                res = int(op1) / int(op2)
                stack.append(res)
            elif token == "-":
                op2 = stack.pop()
                op1 = stack.pop()
                res = int(op1) - int(op2)
                stack.append(res)
            else:
                stack.append(token)
        
        return int(stack.pop())
            
                