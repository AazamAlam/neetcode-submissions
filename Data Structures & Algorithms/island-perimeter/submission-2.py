class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:  
        #DFS self tried using soln logic (track a set of visited nodes to avoid double countine, and for each node that is out of bounds or is water increment perimeter)      
        visited = set()
        perim = 0
        def dfs(coord):
            nonlocal perim
            i, j = coord
            visited.add(coord)

            neighbors = [(i-1, j), (i+1,j), (i,j-1), (i,j+1)]
            for neighbor in neighbors:
                if 0 > neighbor[0] or neighbor[0] >= len(grid) or 0 > neighbor[1] or neighbor[1] >= len(grid[0]) or grid[neighbor[0]][neighbor[1]] == 0:
                    perim += 1
                elif neighbor not in visited:
                    dfs(neighbor)
            
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    dfs((i, j))
                    return perim

