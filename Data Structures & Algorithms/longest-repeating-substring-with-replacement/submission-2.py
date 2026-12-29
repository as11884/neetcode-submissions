class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        record = {}
        length = 0
        nonunique_sum = 0
        
        kk = k
        for r in range(len(s)):
            record[s[r]] = record.get(s[r], 0) + 1
            while (r - L + 1) - max(record.values()) > k:
                record[s[L]] -= 1
                L += 1
            length = max(length, r - L + 1)
        return length 
        