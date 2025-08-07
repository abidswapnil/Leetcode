class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:      
      ans, i, j = 0, 0, 0
      
      while j < len(s):
        if maxCost >= abs(ord(s[j]) - ord(t[j])):
          maxCost -= abs(ord(s[j]) - ord(t[j]))
          j += 1
        else:
          ans = max(ans, j - i)
          maxCost += abs(ord(s[i]) - ord(t[i]))
          i += 1
          
      ans = max(ans, j - i)
      return ans   