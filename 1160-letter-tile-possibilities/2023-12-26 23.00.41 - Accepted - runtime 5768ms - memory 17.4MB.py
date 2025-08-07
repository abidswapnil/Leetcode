class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
      s = []
      for i in range(1, len(tiles)+1):
        x = permutations(tiles,i)
        for j in x:
          if j not in s:
            s.append(j)
      
      return len(s)