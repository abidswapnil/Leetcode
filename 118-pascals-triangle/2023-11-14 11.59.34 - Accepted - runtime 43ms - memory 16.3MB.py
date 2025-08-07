class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
      res = [[0]*i for i in range(1, numRows+1)]
      
      for a in range(len(res)):
        for b in range(len(res[a])):
          if not b or b == len(res[a]) - 1:
            res[a][b] = 1
          else:
            res[a][b] = sum(res[a-1][b-1:b+1])
      
      return res