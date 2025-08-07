class Solution:
  def threeConsecutiveOdds(self, arr: list[int]) -> bool:
    c = 0
    hasConsecutiveOdds = False
    for num in arr:
      if num % 2 != 0:
        c +=1
        if c >= 3: hasConsecutiveOdds = True
      else: c = 0
    return hasConsecutiveOdds

s = Solution()
print(s.threeConsecutiveOdds(arr = [2,6,4,1]))