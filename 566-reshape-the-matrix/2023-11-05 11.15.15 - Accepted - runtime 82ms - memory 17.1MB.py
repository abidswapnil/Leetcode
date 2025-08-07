class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
      cnt, res, col = 0, [], []

      if len(mat)*len(mat[0]) != c*r:
        return mat
      
      mat = [x for y in mat for x in y]
      
      for i in range(r):
        for j in range(c):
          col.append(mat[cnt])
          cnt += 1
        res.append(col)
        col = []
      return res