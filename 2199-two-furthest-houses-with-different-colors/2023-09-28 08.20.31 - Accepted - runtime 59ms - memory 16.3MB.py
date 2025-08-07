class Solution:
  def maxDistance(self, colors: List[int]) -> int:
    max_d = float('-inf')
    i, j = 0, 0+1
    
    while i < len(colors):
      while j < len(colors):
        if colors[i] != colors[j]:
          d = j - i
          max_d = max(d, max_d)
        j +=1
      i +=1
      j = i+1
    
    return max_d