class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        freqSet = set()
        maxLen = 0

        for r in range(len(s)):
            while l < r and s[r] in freqSet:
                freqSet.remove(s[l])
                l += 1
            maxLen = max(maxLen, r - l + 1)
            freqSet.add(s[r])
        return maxLen