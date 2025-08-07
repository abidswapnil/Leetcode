class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
      l, r = 0, 0
      dic = defaultdict()
      mx = 0
      
      while r < len(s):
        dic[s[r]] = dic.get(s[r], 0) + 1
        while dic[s[r]] > 2:
          dic[s[l]] -= 1
          l += 1
        mx = max(mx, r-l+1)
        r += 1
      
      return mx