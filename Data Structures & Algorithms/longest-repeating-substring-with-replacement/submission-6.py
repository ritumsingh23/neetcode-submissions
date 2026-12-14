class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqDict = {}
        l = 0
        maxLen = 0

        for r in range(len(s)):
            freqDict[s[r]] = freqDict.get(s[r], 0) + 1
            # print(l, r ,r - l + 1,max(freqDict.values()), list(freqDict.values()), k)
            while l < r and r - l + 1 - max(freqDict.values()) > k:
                # print("invalid situation ^")
                freqDict[s[l]] -= 1
                l += 1
            # print(f"length after valid situation reached = {r - l + 1}")
            # print("--------------------------")
            
            maxLen = max(maxLen, r - l + 1)
        return maxLen