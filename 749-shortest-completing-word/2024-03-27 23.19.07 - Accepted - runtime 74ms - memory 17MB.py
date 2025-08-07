class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: List[str]) -> str:
      s = ''
      for a in licensePlate:
        if a.isalpha(): s += a.lower()
      
      words.sort(key=lambda x:len(x))
      c = Counter(s)
      
      for w in words:
        d = Counter(w)
        allSet = True
        
        for k in list(c.keys()):
          if d[k] < c[k]: allSet &= False
          else: allSet &= True
        
        if allSet: return w