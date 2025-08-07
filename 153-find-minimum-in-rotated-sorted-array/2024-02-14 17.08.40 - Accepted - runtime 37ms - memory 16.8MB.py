class Solution:
    def findMin(self, nums: List[int]) -> int:
      lo, hi, mn = 0, len(nums) - 1, float('inf')
      
      while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[lo] <= nums[mid]:
          mn = min(mn, nums[lo])
          lo = mid + 1
        elif nums[mid] <= nums[hi]:
          mn = min(mn, nums[mid])
          hi = mid - 1
      
      return mn