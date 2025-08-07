class Solution:
  def countGoodRectangles(self, rectangles: list[list[int]]) -> int:
    max_side_length =  max([min(x) for x in rectangles])
    
    c = 0
    
    for r in rectangles:
      if min(r) == max_side_length:
        c += 1
    return c
  
s = Solution()
print(s.countGoodRectangles(rectangles = [[2,3],[3,7],[4,3],[3,7]]))