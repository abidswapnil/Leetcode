class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
      n, m = defaultdict(int), defaultdict(int)
      
      for i in range(len(nums1)):
        if nums1[i] in nums2:
          n[i] += 1
      
      for j in range(len(nums2)):
        if nums2[j] in nums1:
          m[j] += 1
          
      return [len(n), len(m)]
