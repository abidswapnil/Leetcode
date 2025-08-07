class Solution:
    def tictactoe(self, moves: List[List[int]]) -> str:
      mat = [[0 for _ in range(3)] for _ in range(3)]
      def isWinner(mat):
        rows = mat
        cols = [list(x) for x in zip(*mat)]
        dias = [[mat[0][0], mat[1][1], mat[2][2]],[mat[0][2], mat[1][1], mat[2][0]]]
        if ['A', 'A', 'A'] in rows+cols+dias:
          return 'A'
        elif ['B', 'B', 'B'] in rows+cols+dias:
          return 'B'
        
      res = None
      for i in range(len(moves)):
        x, y = moves[i]
        mat[x][y] = 'B' if i%2 else 'A'
        res = isWinner(mat)
      if res:
        return res
      elif len(moves) >= 9:
        return "Draw"
      return "Pending"