class Solution:
    def maxVowels(self, s: str, k: int) -> int:
      vowels = 'aeiou'
      
      l, r = 0, 0
      count = 0
      ans = 0
      while r < len(s):
        while r - l < k:
          if s[r] in vowels:
            count += 1
          r += 1
        ans = max(ans, count)
        
        if s[l] in vowels:
          count -= 1
        l += 1
      
      return ans