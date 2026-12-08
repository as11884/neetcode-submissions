class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        prevrow = [0] * n

        for i in range(m - 1, -1, -1):
            currow = [0] * n
            currow[n-1] = 1
            for j in range(n - 2, -1, -1):
                currow[j] = currow[j + 1] + prevrow[j]
            prevrow = currow
        return prevrow[0]
