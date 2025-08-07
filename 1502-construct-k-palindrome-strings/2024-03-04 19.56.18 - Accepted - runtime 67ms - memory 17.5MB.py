class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
      if len(s) == k: return True
      if k > len(s): return False
      c = Counter(s)
      count = 0
      for v in c.values():
        if v%2: count+=1
        
      return count <= k