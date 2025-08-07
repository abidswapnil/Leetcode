from typing import List


class Solution:
  def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
    map = {}
    
    for i in range(len(nums)):
      if nums[i] not in map:
        map[nums[i]] = i
      else:
        if abs(map[nums[i]] - i) <= k:
          return True
        else:
          map.pop(nums[i])
          map[nums[i]] = i
    
    return False


s = Solution()
print(s.containsNearbyDuplicate( nums = [1,2,3,1,2,3], k = 2))
