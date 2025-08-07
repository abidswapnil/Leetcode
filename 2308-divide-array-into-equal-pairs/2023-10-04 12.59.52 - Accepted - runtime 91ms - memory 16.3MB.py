from collections import Counter

class Solution:
  def divideArray(self, nums: List[int]) -> bool:
    map = Counter(nums)
    
    for i, j in map.items():
      if j % 2: return False
    return True