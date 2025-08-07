class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
      m = {'ab':x, 'ba':y}
      ab = m.keys()
      stack = sorted(ab, key=lambda x:m[x], reverse=True)
      score = 0
      
      bin = []
      
      for st in stack:
        for char in s:
          if bin and bin[-1]+char == st:
            score += m[st]
            bin.pop()
          else:
            bin.append(char)
        s = ''.join(bin)
        bin = []
      
      return score