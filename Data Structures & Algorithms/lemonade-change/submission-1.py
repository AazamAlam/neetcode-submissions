class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        x = y = z = 0
        for bill in bills:
            change = bill - 5

            if change == 5:
                if x:
                    x -= 1
                else:
                    return False 
                y += 1
            elif change == 15:
                if x and y:
                    x -= 1
                    y -= 1
                elif x >= 3:
                    x -= 3
                else:
                    return False
                z += 1
            else: #change is 0
                x += 1
        
        return True