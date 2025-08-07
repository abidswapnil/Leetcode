class Solution:
  def largestAltitude(self, gain: list[int]) -> int:
    altitudes = [0]
    a = 0
    for g in gain:
      a -= altitudes[0] - g
      altitudes.append(a)
      
    return max(altitudes)

s = Solution()
print(s.largestAltitude(gain = [-4,-3,-2,-1,4,3,2]))