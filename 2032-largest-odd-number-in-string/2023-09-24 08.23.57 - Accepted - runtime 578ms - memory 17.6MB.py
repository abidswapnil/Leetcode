class Solution:
  def largestOddNumber(self, num: str) -> str:
    max_odd = ''
    for i in range(len(num)):
      if int(num[i]) % 2: max_odd = num[:i+1]
    
    return max_odd
    
s = Solution()
print(s.largestOddNumber(num="10133890"))
