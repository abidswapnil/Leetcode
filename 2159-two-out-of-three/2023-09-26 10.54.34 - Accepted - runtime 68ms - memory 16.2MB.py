class Solution:
  def twoOutOfThree(self, nums1: List[int], nums2: List[int], nums3: List[int]) -> list[int]:
    
    a = set(nums1) & set(nums2)
    b = set(nums2) & set(nums3)
    c = set(nums1) & set(nums3)
    
    return list(a | b | c)
