class Solution:

  def longestCommonPrefix(self, strs: list[str]) -> str:
    if not strs:
      return ""

    for i in range(len(strs[0])):
      char = strs[0][i]
      for s in strs[1:]:
        # Stop if we reach the end of a string or find a mismatch
        if i >= len(s) or s[i] != char:
          return strs[0][:i]

    return strs[0]