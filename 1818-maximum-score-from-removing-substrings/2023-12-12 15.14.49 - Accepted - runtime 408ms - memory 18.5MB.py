class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
      m = {'ab':x, 'ba':y}
      ab = m.keys()
      stack = sorted(ab, key=lambda x:m[x], reverse=True)
      score = 0
      
      bin = []
      
      for char in s:
        if bin and bin[-1]+char == stack[0]:
          score += m[stack[0]]
          bin.pop()
        else:
          bin.append(char)
          
      s = ''.join(bin)
      bin = []
      
      for char in s:
        if bin and bin[-1]+char == stack[1]:
          score += m[stack[1]]
          bin.pop()
        else:
          bin.append(char)
      
      return score