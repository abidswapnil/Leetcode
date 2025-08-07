class Solution(object):
  def heightChecker(self, heights):
    expected = sorted(heights)
    c = 0
    
    for i,j in zip(expected, heights):
      if i != j:
        c+=1
    
    return c
    
s = Solution()
print(s.heightChecker(heights = [1,2,3,4,5]))