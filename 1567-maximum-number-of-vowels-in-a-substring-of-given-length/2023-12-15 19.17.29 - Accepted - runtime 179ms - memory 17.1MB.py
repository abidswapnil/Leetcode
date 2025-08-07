class Solution:
    def maxVowels(self, s: str, k: int) -> int:
      v = ['a', 'e', 'i', 'o', 'u']
      count, max_count, i, j = 0, 0, 0, 0
      
      for a in s[i:i+k]:
        if a in v: count += 1
      max_count = max(count, max_count)
      
      while j < len(s)-k:
        
        if s[j] in v:
          count -= 1
        if s[j+k] in v:
          count += 1

        max_count = max(count, max_count)  
        j += 1

      return max_count