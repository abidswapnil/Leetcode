class Solution:
    def minNumber(self, nums1: List[int], nums2: List[int]) -> int:
      res = set(nums1) & set(nums2)
      if res:
        return min(res)
      else:
        temp = [min(nums1), min(nums2)]
        res = int(str(min(temp))+str(max(temp)))
        
      return res