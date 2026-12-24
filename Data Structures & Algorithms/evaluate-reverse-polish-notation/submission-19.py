class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = set(["+", "*", "-", "/"])
        result = 0

        for token in tokens:
            if token in ops:
                num2 = int(stack.pop())
                num1 = int(stack.pop())

                if token == "+":
                    stack.append(num1 + num2)
                elif token == "-":
                    stack.append(num1 - num2)
                elif token == "/":
                    stack.append(int(num1 / num2))
                else:
                    stack.append(num1 * num2)
                # print(num1, num2, token, stack[-1])
            else:
                stack.append(token)
        
        return int(stack.pop())