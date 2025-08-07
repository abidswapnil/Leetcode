class Solution:
  def numberOfMatches(self, n: int) -> int:
    played = 0
    while n >=2:
      matches = n//2
      if not n%2:
        n = matches
      else:
        n = matches +1
      played +=matches
      
    return played

s = Solution()
print(s.numberOfMatches(n=7))