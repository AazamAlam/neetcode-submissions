class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            #can create variables as well
            if token == '+':
                stack.append(stack.pop() + stack.pop())
            elif token == '-':
                stack.append(- stack.pop() + stack.pop())
            elif token == '*':
                stack.append(stack.pop() * stack.pop())
            elif token == '/':
                den = stack.pop()
                num = stack.pop()
                stack.append(int(num/den))
            else:
                stack.append(int(token))
        
        return stack[0]
            
            