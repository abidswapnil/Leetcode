class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
      m,n=len(mat), len(mat[0])
      if m==n==1:
        return [0, 0]
        
      res = [[-1 for _ in range(n+2)] for _ in range(m+2)]
      mx = -1
      for i in range(m):
        for j in range(n):
          res[i+1][j+1]= mat[i][j]
          
      for i in range(1, m+1):
        for j in range(1, n+1):
          mx = max(mx, res[i-1][j], res[i+1][j], res[i][j-1], res[i][j+1])
      
      for i in range(m):
        for j in range(n):
          if mat[i][j] == mx:
            return [i, j]