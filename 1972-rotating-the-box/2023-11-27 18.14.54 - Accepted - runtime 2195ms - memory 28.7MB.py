class Solution:
    def rotateTheBox(self, box: List[List[str]]) -> List[List[str]]:
      mat, prev = box[::-1], None
      
      for i in range(len(mat)):
        y = 0
        for j in range(len(mat[0])):
          if mat[i][j] == '*':
            y = j+1
          if prev:
            if prev == '#' and mat[i][j] == '.':
              tmp = mat[i][j]
              mat[i][j] = '#'
              mat[i].pop(j)
              mat[i].insert(y, tmp)
              y += 1

          prev = mat[i][j]
        
      return [list(x) for x in zip(*mat)]
