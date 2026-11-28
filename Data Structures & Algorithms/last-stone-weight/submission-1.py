class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        heapq.heapify_max(stones)
        
        while len(stones) >= 2:
            l1 = heapq.heappop_max(stones)
            l2 = heapq.heappop_max(stones)
            if l1 > l2:
                l1 = l1 - l2
                heapq.heappush_max(stones, l1)
            elif l1 < l2:
                l2 = l2 - l1
                heapq.heappush_max(stones, l2)
        
        return heapq.heappop_max(stones) if len(stones) > 0 else 0
                
        