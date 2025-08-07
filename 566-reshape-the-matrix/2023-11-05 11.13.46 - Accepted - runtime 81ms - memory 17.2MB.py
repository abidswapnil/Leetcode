class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
      m, n, cnt = len(mat), len(mat[0]), 0
      if m*n != c*r:
        return mat
      
      mat = [x for y in mat for x in y]
      res, col = [], []
      
      for i in range(r):
        for j in range(c):
          col.append(mat[cnt])
          cnt += 1
        res.append(col)
        col = []
      return res