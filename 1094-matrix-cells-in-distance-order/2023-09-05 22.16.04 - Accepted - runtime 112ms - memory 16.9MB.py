class Solution(object):
  def allCellsDistOrder(self, rows, cols, rCenter, cCenter):
    max_distance = float('inf')
    coordinates = []
    
    for row in range(rows):
      for col in range(cols):
        distance = abs(rCenter - row) + abs(cCenter - col)
        if distance < max_distance:
          coordinates.append((distance, [row, col]))
    
    result = sorted(coordinates)
    return [x[1] for x in result]

s = Solution()
print(s.allCellsDistOrder(rows=2, cols=3, rCenter=1, cCenter=2))
