class Solution:
  def squareIsWhite(self, coordinates: str) -> bool:
    prev = None
    for c in coordinates:
      if prev and (prev+int(c)) % 2:
        return True
      prev = ord(c)-96
    return False

s = Solution()
print(s.squareIsWhite(coordinates = "a1"))