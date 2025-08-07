class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
      l, r, ans = 0, 0, 0
      s = defaultdict()
      
      while r < len(fruits):
        s[fruits[r]] = s.get(fruits[r], 0) + 1
        r += 1
        
        while len(s.keys()) > 2:
          s[fruits[l]] -= 1
          if not s[fruits[l]]: s.pop(fruits[l])
          l += 1
        
        ans = max(ans, r - l)
      
      return ans