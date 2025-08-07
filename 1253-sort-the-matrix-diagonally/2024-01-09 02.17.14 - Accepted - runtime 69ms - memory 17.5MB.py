class Solution:
    def diagonalSort(self, mat: List[List[int]]) -> List[List[int]]:
      m, n = len(mat), len(mat[0])
      temp, x, y = [], None, None

      mx, mn = max(m,n), min(m,n)

      for j in range(m+n-1):
        if j < mn:
          rng = j + 1
        elif mn <= j < mx:
          rng = mn
        else:
          rng = m+n-j-1
        for i in range(rng):
          r = m + i - j - 1 if j < m else i
          c = i if j < m else j - m + i + 1
          
          temp.append(mat[r][c])
          x,y = r,c
        
        temp.sort()
        while temp:
          mat[x][y]=temp.pop()
          x -= 1
          y -= 1

      return mat 