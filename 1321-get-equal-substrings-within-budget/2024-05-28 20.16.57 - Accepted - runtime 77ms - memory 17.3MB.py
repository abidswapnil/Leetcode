class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
      ans = 0
      
      i, j = 0, 0
      while j < len(s):
        cost = abs(ord(s[j]) - ord(t[j]))
        if maxCost >= cost:
          j += 1
          maxCost -= cost
        else:
          ans = max(ans, j - i)
          maxCost += abs(ord(s[i]) - ord(t[i]))
          i += 1
          
      ans = max(ans, j - i)
      return ans   