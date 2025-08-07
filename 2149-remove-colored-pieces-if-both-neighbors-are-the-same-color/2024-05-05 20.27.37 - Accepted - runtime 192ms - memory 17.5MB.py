class Solution:
    def winnerOfGame(self, colors: str) -> bool:
      a, b, i = 0, 0, 0
      
      while i < len(colors):
        j = i
        while i < len(colors) and colors[i] == 'A':
          i += 1
        a += max(0, i - j - 2)
        
        j = i
        while i < len(colors) and colors[i] == 'B':
          i += 1
        b += max(0, i - j - 2)
      
      return a > b 