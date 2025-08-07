class Solution:
    def modifiedMatrix(self, matrix: List[List[int]]) -> List[List[int]]:
      cols = [list(x) for x in zip(*matrix)]
      m, n = len(matrix), len(matrix[0])

      for r in range(m):
        for c in range(n):
          if matrix[r][c] == -1:
            matrix[r][c] = max(cols[c])

      return matrix