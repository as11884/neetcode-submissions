class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        word = set()
        length = 0
        for i in range(len(s)):
            while s[i] in word:
                word.remove(s[L])
                L += 1
            word.add(s[i])
            length = max(length, i - L + 1)
        return length
            
            

        
        