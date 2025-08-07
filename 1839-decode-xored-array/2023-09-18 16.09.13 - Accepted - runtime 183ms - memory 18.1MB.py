class Solution:
  def decode(self, encoded: list[int], first: int) -> list[int]:
    decoded = [first]
    for num in encoded:
      decoded.append(num ^ decoded[-1])
    return decoded
s = Solution()
print(s.decode(encoded = [6,2,7,3], first = 4))