class Solution:
    def winnerOfGame(self, colors: str) -> bool:
      map = {'A': 0, 'B': 0}
      prev = colors[0]
      i, j = 1, 0
      
      while i < len(colors):
        if prev != colors[i]:
          map[colors[i-1]] += max(0, i - j - 2)
          j = i

        prev = colors[i]
        i += 1
        
      map[colors[i-1]] += max(0, i - j - 2)
      
      return map['A'] > map['B']