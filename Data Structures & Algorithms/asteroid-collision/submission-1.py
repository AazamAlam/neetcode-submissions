class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for speed in asteroids:
            if speed < 0:
                while stack and stack[-1] > 0 and abs(speed) > stack[-1]:
                    stack.pop()
                
                if stack and stack[-1] > 0 and abs(speed) == stack[-1]:
                    stack.pop()
                else:
                    if not stack or stack[-1] < 0:
                        stack.append(speed)
            else:
                stack.append(speed)
        
        return stack