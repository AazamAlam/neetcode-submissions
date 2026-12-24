class Solution:
    def isPathCrossing(self, path: str) -> bool:
        x = 0
        y = 0
        coords = set()
        coords.add((x,y))

        for char in path:
            if char == "N":
                y += 1
            elif char == "E":
                x += 1
            elif char == "S":
                y -= 1
            elif char == "W":
                x -= 1

            if (x,y) in coords:
                return True
            else:
                coords.add((x,y))
            #print(coords)
        
        return False