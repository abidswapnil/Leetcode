class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
      matrix = [[0 for _ in range(n)]for _ in range(n)]
      
      for j in range(n - (n // 2)):
        forward = matrix[j][j-1]+1
        matrix[j][j:n-j] = [i for i in range(forward, forward+n-2*j)]
        s, e = j + 1, n - j
        
        for i in range(s, e):
          matrix[i][-1 - j] = matrix[i-1][-1 - j]+1
        if s < e:
          backward = matrix[-j-1][-j-1]+1
          matrix[-1 - j][j:n - 1 - j] = [i for i in range(backward, backward+n-2*j-1)][::-1]
          if j < n // 2:
            for k in range(e - 2, s - 1, -1):
              matrix[k][j] = matrix[k+1][j]+1
      
      return matrix