class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m,n = len(obstacleGrid), len(obstacleGrid[0])
        prevRow = [0] * n

        for i in range(m - 1, -1, -1):
            currow = [0] * n
            if obstacleGrid[i][n-1] == 0:
                currow[n-1] = 1 if i == m - 1 else prevRow[n-1]
            for j in range(n - 2, -1, -1):
                if obstacleGrid[i][j] == 0:
                    currow[j] = prevRow[j] + currow[j+1] 
                else:
                    currow[j] = 0

            prevRow = currow

        return prevRow[0]