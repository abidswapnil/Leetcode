class Solution:
  def minimumDifference(self, nums: List[int], k: int) -> int:
    l = len(nums)
    nums.sort()
    
    min_score = float('inf')
    for i in range(l-k+1):
      score = max(nums[i:i+k]) - min(nums[i:i+k])
      min_score = min(min_score, score)
    
    return min_score
  