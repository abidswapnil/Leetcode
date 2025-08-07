class Solution:
    def minDeletions(self, s: str) -> int:
      c = Counter(s)
      ans, freq = 0, set()
      
      for v in c.values():
        while v and v in freq:
          v -= 1
          ans += 1
        freq.add(v)
          
      return ans