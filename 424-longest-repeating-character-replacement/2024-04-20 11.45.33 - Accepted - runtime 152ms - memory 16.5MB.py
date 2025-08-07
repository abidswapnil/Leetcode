class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
      l, r = 0, 0
      
      longest = 0
      map = defaultdict()
      
      while r < len(s):
        map[s[r]] = map.get(s[r], 0) + 1
        r += 1
        
        while map and r - max(map.values()) - l > k or len(map.values()) > k+1:
          map[s[l]] -= 1
          if not map[s[l]]: map.pop(s[l])
          longest = max(longest, sum(map.values()))
          l += 1
        
      longest = max(longest, sum(map.values()))
      return longest