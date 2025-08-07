class Solution:
    def equalFrequency(self, word: str) -> bool:
      wrd = list(word)
      
      for i in range(len(wrd)):
        p = wrd.pop(i)
        
        x = Counter(wrd)
        y = len(set(x.values()))
        
        if y == 1:
          return True
        else: wrd.insert(i, p)
      
      return False
