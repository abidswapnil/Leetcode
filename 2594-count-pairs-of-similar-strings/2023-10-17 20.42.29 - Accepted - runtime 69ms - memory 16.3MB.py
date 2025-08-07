class Solution:
    def similarPairs(self, words: List[str]) -> int:
      res = [''.join(sorted(set(s))) for s in words]
      c, i, j = 0, 0, 0+1
      
      while i < len(res):
        while j < len(res):
          if res[i] == res[j]:
            c += 1
          j += 1
        i += 1; j = i+1
        
      return c   