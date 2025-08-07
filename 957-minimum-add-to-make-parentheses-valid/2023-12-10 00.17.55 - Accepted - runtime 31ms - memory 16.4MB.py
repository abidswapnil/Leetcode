class Solution:
    def minAddToMakeValid(self, s: str) -> int:
      close, open = 0, 0
    
      for p in s:
        if p == "(":
          open += 1
        else:
          if open:
            open -= 1
          else:
            close += 1
            
      return open + close