class Solution:
  def isCovered(self, ranges: list[list[int]], left: int, right: int) -> bool:
    ranges = [y for x in ranges for y in range(x[0], x[1]+1)]
    subranges = [x for x in range(left, right+1)]
    for n in subranges:
      if n not in ranges: return False
    return True

s = Solution()
print(s.isCovered(ranges =[[1,50]], left = 1, right = 50))