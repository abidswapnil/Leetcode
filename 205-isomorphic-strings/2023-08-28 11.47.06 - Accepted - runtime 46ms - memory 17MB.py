class Solution:
  def isIsomorphic(self, s, t):
    map = {}
    if len(set(s)) == len(set(t)):
      for a,b in zip(list(s),list(t)):
        if a not in map:
          map[a] = b
      for i in range(len(t)):
        if t[i] != map[s[i]]:
          return False
      return True
    return False

s = Solution()
print(s.isIsomorphic(s = "bbbaaaba", t = "aaabbbab"))