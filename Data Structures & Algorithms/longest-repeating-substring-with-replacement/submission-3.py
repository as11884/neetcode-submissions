class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        record = {}
        length = 0
        maxFreq = 0
        for r in range(len(s)):
            record[s[r]] = record.get(s[r], 0) + 1
            maxFreq = max(maxFreq, record[s[r]])
            while (r - L + 1) - maxFreq > k:
                record[s[L]] -= 1
                L += 1
            length = max(length, r - L + 1)
        return length 
        