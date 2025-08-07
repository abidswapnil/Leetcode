class Solution(object):
  def addToArrayForm(self, num, k):
    n = int(''.join([str(i) for i in num]))
    l = list(str(n+k))
    return [int(d) for d in l]
  
s = Solution()
print(s.addToArrayForm(num = [1,2,0,0], k = 34))