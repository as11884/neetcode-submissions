class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        
        i = 3
        prev, cur = 1, 2
        while i <= n:
            nex = prev + cur
            prev = cur
            cur = nex
            i += 1
        
        return cur
        