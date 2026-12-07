from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        if grid[0][0] != 0:
            return -1
        visited = set([(0,0)])
        queue = deque([(0,0)])

        directions = ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1))
        length = 1
        while queue:
            for i in range(len(queue)):
                point = queue.popleft()
                if point[0] == ROWS - 1 and point[1] == COLS -1:
                    return length
                for direction in directions:
        
                    new_row, new_col = point[0] + direction[0], point[1] + direction[1]
                    if new_row < 0 or new_col <0 or new_row >= ROWS or new_col >= COLS or (new_row, new_col) in visited or grid[new_row][new_col] == 1:
                        continue
                    
                    queue.append((new_row, new_col))
                    visited.add((new_row, new_col))
                
            length += 1
        return -1

        