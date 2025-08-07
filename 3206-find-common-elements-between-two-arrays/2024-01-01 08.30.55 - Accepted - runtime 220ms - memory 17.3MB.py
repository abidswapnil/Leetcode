class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
      s = set(nums1) & set(nums2)
      c1, c2 = Counter(nums1), Counter(nums2)
      res = [0,0]
      
      for n in s:
        res[0] += c1[n]
        res[1] += c2[n]
      
      return res
