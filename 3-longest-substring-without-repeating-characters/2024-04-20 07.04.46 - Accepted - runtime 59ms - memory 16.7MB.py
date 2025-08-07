class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
      l, r, longest = 0, 0, 0
      map = defaultdict()
      
      while r < len(s):
        map[s[r]] = map.get(s[r], 0) + 1
        while map[s[r]] > 1:
          map[s[l]] -= 1
          l += 1
        longest = max(longest, r - l + 1)
        r += 1
        
      longest = max(longest, r - l)
      
      return longest