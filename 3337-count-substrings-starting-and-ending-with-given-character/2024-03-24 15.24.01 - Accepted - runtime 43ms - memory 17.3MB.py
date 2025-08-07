class Solution:
    def countSubstrings(self, s: str, c: str) -> int:
      count, prev = 0, 0
      for l in s:
        if l == c: count += 1
      return count*(count+1)//2