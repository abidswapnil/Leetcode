class Solution:
    def minAddToMakeValid(self, s: str) -> int:
      stack = ['(','{','[']
      close, open = 0, 0
      for p in s:
        if p in stack:
          open += 1
        else:
          if open:
            open -= 1
          else:
            close += 1
      return open + close