class Solution:
  def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
    
    total = 0
    
    res = sorted([x[::-1] for x in boxTypes])
    for i in range(len(res)-1, -1, -1):
      u, b = res[i]
      if truckSize >= b:
        total += u * b
        truckSize -= b
      else:
        total += u * truckSize
        break
    
    return total
    
s = Solution()
print(s.maximumUnits(boxTypes = [[1,3],[2,2],[3,1]], truckSize = 4))