class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
      S, T, c = [], [], []
      
      for l in target:
        S.append(s.count(l))
        T.append(target.count(l))
        
      for i, j in zip(S, T):
        c.append(i//j)
      
      return min(c)