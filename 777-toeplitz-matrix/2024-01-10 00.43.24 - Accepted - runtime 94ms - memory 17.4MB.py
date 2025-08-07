class Solution:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
      m, n = len(matrix), len(matrix[0])
      temp, mx, mn, res = [], max(m, n), min(m, n), True
      
      mx, mn = max(m, n), min(m, n)
      
      for j in range(m + n - 1):
        if j < mn:
          rng = j + 1
        elif mn <= j < mx:
          rng = mn
        else:
          rng = m + n - j - 1
        
        for i in range(rng):
          r = m + i - j - 1 if j < m else i
          c = i if j < m else j - m + i + 1
          
          temp.append(matrix[r][c])
        
        if len(set(temp)) == 1: res &= True
        else: return False
        
        temp = []
      
      return res  