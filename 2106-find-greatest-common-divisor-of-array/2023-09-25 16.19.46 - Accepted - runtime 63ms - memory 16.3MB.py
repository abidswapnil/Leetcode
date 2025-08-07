class Solution:
  def findGCD(self, nums: list[int]) -> int:
    mn, mx = min(nums), max(nums)
    gcd = 0
    
    for i in range(1, mn+1):
      if not mn % i and not mx % i:
        gcd = max(i, gcd)
    return gcd
 
s = Solution()
print(s.findGCD(nums = [3,3]))