class Solution:
    def numSpecial(self, mat: List[List[int]]) -> int:
      stack, r, c, cnt = [], [], [], 0
      
      for i in range(len(mat)):
        for j in range(len(mat[0])):
          if mat[i][j]:
            stack.append([i, j])
            r.append(i)
            c.append(j)
      
      for s in stack:
        if r.count(s[0]) == c.count(s[1]) == 1:
          cnt += 1
      
      return cnt