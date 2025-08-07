class Solution:
  def countGoodSubstrings(self, s: str) -> int:
    i,c = 0, 0
    while i < len(s)-2:
      if len(s[i:i+3]) == len(set(s[i:i+3])):
        c += 1
      i+=1
    return c
s = Solution()
print(s.countGoodSubstrings(s = "xyzzaz"))