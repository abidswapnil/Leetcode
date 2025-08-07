class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
      i, j = 0, 0
      k, l = 0, 0
      r, c = [], []
      
      while i < len(matrix):
        while j < len(matrix[0]):
          if not matrix[i][j]:
            r.append(i)
            c.append(j)
          j +=1
        i += 1; j = 0
      
      while k < len(matrix):
        while l < len(matrix[0]):
          if k in r or l in c:
            matrix[k][l] = 0
          l += 1
        k += 1; l = 0
      
      return matrix