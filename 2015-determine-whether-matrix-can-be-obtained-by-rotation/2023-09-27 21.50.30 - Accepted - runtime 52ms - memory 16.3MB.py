class Solution:
  def findRotation(self, mat: list[list[int]], target: list[list[int]]) -> bool:
    def matRotor(m):
      rl, cl = len(m), len(m[0])
      
      n, row = [], []
      
      i, j = 0, 0
      
      while j < cl:
        while i < rl:
          row.append(m[i][j])
          break
        i += 1
        if i == rl:
          i = 0; j += 1
          n.append(row[::-1])
          row = []
      return n
    
    if len(mat)*len(mat[0]) != len(target)*len(target[0]):
      return False
    
    r = 0
    while r <= max(len(mat), len(mat[0])) + 1:
      mat = matRotor(mat)
      if mat == target:
        return True
      r += 1
      
    return False
      