class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:
      m, n, stack = len(mat), len(mat[0]), []
      
      if m == 1:
        return mat.pop()
        
      for j in range(m+n-1):
        rng = j + 1 if j < m else j + m - 1
        for i in range(rng):
          r = i if j%2 else j-i
          c = j - i if j%2 else i
          if r < m and c < n:
            stack.append(mat[r][c])

      return stack