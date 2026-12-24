class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #optimal solution (use pairs arranged in reverse, find fleets if time does not increase as you add on to the stack, ie stack should be increasing in time)
        pairs = [(p,s) for p,s in zip(position, speed)]
        pairs.sort(reverse=True)
        
        stack = []

        for pair in pairs:
            time = (target - pair[0]) / pair[1]
    
            if not stack or time > stack[-1]:
                stack.append(time)
        
        print(stack)
        return len(stack)