class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
      m, n, s = len(board), len(board[0]), 0
      b = board.copy()
      board[:] = [[0 for _ in range(n)] for _ in range(m)]
      
      for i in range(m):
        rowStart, rowEnd = max(0, i - 1), min(m, i + 2)
        for j in range(n):
          colStart, colEnd = max(0, j - 1), min(n, j + 2)
          for k in range(rowStart, rowEnd):
            s += sum(b[k][colStart:colEnd])
          s -= b[i][j]
          if b[i][j]:
            if s == 2 or s == 3:
              board[i][j] = 1
            else:
              board[i][j] = 0
          else:
            if s == 3:
              board[i][j] = 1
          s = 0
      return board