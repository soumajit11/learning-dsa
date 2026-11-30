class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        r=0
        maxlen = 0
        last = {}
        while r < len(s):
            if s[r] in last and last[s[r]]>=l:
                l = last[s[r]] + 1
            last[s[r]] = r
            r+=1
            maxlen = max(maxlen, r-l)
        return maxlen

