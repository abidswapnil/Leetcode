class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
      m, n, res = len(matrix), len(matrix[0]), []
      mn = min(m,n)

      if m == 1:
        return matrix[0]
      
      if n == 1:
        return [x for y in matrix for x in y]
      
      for j in range(mn-(mn//2)):
        res.extend(matrix[j][j:n - j])
        s, e = j + 1, m - j
        
        for i in range(s, e):
          res.append(matrix[i][-1 - j])
        if s < e:
          res.extend(matrix[-1 - j][j:n - 1 - j][::-1])
          if j < n//2:
            for k in range(e - 2, s - 1, -1):
              res.append(matrix[k][j])
      
      return res