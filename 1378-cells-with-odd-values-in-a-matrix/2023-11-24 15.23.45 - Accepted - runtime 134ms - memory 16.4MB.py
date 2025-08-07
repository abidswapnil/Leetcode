class Solution:
    def oddCells(self, m: int, n: int, indices: List[List[int]]) -> int:
      mat = [[0 for _ in range(n)] for _ in range(m)]
      cnt = 0
      for ind in indices:
        for r in range(m):
          for c in range(n):
            if r == ind[0]:mat[r][c] += 1
            if  c == ind[1]:mat[r][c] +=1
      
      for i in range(len(mat)):
        for j in range(len(mat[0])):
          if mat[i][j]%2: cnt +=1
          
      return cnt
