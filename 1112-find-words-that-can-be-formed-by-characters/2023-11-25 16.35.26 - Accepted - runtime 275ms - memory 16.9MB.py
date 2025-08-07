class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
      c, b = {}, 0
      ln = 0
      for l in chars:
        c[l] = c.get(l, 0) + 1
        
      for w in words:
        lc = {p:w.count(p) for p in w}
        
        for l in lc:
          if l not in c or lc[l] > c[l]:
            b = 1
            break
        ln += len(w) if not b else 0
        b = 0
      
      return ln