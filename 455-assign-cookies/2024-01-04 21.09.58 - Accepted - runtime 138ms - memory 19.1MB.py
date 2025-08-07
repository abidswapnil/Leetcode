class Solution:
  def findContentChildren(self, g, s) -> int:
    g.sort()
    s.sort()
    i, j = 0, 0
    res = 0
    
    while i < len(g) and j < len(s):
      if g[i] <= s[j]:
        res += 1
        i += 1
        j += 1
      else:
        j += 1
    
    return res

# [7,8,9,10]
# [5,6,7,8]