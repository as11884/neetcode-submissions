from collections import deque

class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        if grid[0][0] == 1 or grid[ROWS-1][COLS-1] == 1:
            return -1
        visited = set()
        queue = deque()

        queue.append((0,0))
        visited.add((0,0))

        length = 0
        neighbors = [[1,0], [-1,0], [0,1], [0,-1]]
        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                if r == ROWS - 1 and c == COLS - 1:
                    return length
                
                for dr, dc in neighbors:
                    new_r, new_c = r+dr, c+dc
                    if new_r < 0 or new_c < 0 or new_r >= ROWS or new_c >= COLS or (new_r, new_c) in visited or grid[new_r][new_c] == 1:
                        continue
                    
                
                    queue.append((new_r, new_c))
                    visited.add((new_r, new_c))
            length += 1
        
        return -1


        