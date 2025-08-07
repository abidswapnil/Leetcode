class Solution(object):
  def smallestRangeI(self, nums, k):
    rg = [x for x in range(-k,k+1)]
    min_score = float('inf')
    mini = min(nums)
    maxi = max(nums)
    
    if len(nums)==1 or k==0:
      return max(nums) - min(nums)
    
    i = 1
    j= i-1
    
    while j <= len(rg)-1:
      while i <= len(rg)-1:
        target_min = mini+rg[i]
        target_max = maxi+rg[j]
        if abs(target_max - target_min )< min_score:
          min_score = abs(target_max - target_min)
        i+=1
      j+=1; i-=1
      
    
    return min_score
  
s = Solution()
print(s.smallestRangeI(nums = [1], k = 0))
#[-3, -2, -1, 0, 1, 2, 3]