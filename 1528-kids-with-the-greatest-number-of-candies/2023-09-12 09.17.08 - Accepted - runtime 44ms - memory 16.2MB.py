class Solution:
  def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
    mx = max(candies)
    return [x+extraCandies >= mx for x in candies]
  
s = Solution()
print(s.kidsWithCandies(candies = [4,2,1,1,2], extraCandies = 1))

