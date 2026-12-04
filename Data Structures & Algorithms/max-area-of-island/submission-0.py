class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        direction = ((1,0), (-1,0), (0,1), (0,-1))
        ROWS = len(grid)
        COLS = len(grid[0])
        
        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0
            count = 1
            for dr, dc in direction:
                count += dfs(r+dr, c+dc)
            
            return count
        

        max_count = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    count = dfs(r, c)
                    max_count = max(count, max_count)
        
        return max_count
            
            






