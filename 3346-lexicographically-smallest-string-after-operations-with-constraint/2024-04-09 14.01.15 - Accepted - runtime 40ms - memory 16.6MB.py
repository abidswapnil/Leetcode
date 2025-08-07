class Solution:
    def getSmallestString(self, s: str, k: int) -> str:
      i = 0
      t = ['a']*len(s)
      map = {chr(97 + i): i for i in range(26)}
      
      while k and i < len(s):
        if s[i] != t[i]:
          val = min(26 - map[s[i]] + map[t[i]], map[s[i]])
          if val > k: t[i] = list(map.keys())[map[s[i]] - k]
          k -= min(val, k)
        i += 1
        
      return ''.join(t[:i]) + s[i:]