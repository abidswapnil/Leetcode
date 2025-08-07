class Solution:
  def checkStraightLine(self, coordinates: list[list[int]]) -> bool:
    slope = 0
    
    
    for i in range(len(coordinates) - 2):
      x1, y1 = coordinates[i]
      x2, y2 = coordinates[i + 1]
      x3, y3 = coordinates[i + 2]
      
      slope += (y2 - y1) * (x3 - x1) - (y3 - y1) * (x2 - x1)
      
      if not not slope:
        return False
      
    return not slope


s = Solution()
print(s.checkStraightLine(coordinates=[[1,1],[2,2],[2,1],[3,2]]))
