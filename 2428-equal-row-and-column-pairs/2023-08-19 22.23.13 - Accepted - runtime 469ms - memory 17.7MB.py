class Solution(object):
  def equalPairs(self, grid):
    pair_coun = 0
    l = len(grid)
    for i in range(l):
      cols = []
      for row in grid:
        cols.append(row[i])
      for row in grid:
        if row == cols:
          pair_coun +=1
    return pair_coun

s = Solution()
print(s.equalPairs([[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]]))