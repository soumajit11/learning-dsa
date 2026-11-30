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
            maxlen = max(maxlen, r-l+1)
            r+=1
        return maxlen

