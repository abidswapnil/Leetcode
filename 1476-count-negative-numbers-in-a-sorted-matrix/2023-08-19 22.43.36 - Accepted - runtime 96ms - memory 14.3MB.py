class Solution(object):
  def countNegatives(self, grid):
    count = 0
    for row in grid:
      for elem in row:
        if elem < 0:
          count +=1
    return count
s= Solution()
print(s.countNegatives([[3,2],[1,0]]))