class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""

        matches = 0
        freqS, freqT = {}, {}
        minLen = float('inf')
        res = ""

        for i in range(len(t)):
            freqT[t[i]] = 1 + freqT.get(t[i], 0)

        l = 0
        for r in range(len(s)):
            freqS[s[r]] = freqS.get(s[r], 0) + 1
            if s[r] in freqT and freqS[s[r]] == freqT[s[r]]:
                matches += 1

            while l <= r and matches == len(freqT):
                if r - l + 1 < minLen:
                    minLen = r - l + 1
                    res = s[l:r+1]

                freqS[s[l]] -= 1

                if s[l] in freqT and freqS[s[l]] + 1 == freqT[s[l]]:
                    matches -= 1
                l += 1
        
        return res if minLen != float('inf') else ""                        