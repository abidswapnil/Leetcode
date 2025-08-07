class Solution(object):
  def intersect(self, nums1, nums2):
    result = []
    e = list(set(x for x in nums1 if x in nums2))
    c = [min(nums1.count(x), nums2.count(x)) for x in e]
    for e, c in zip(e, c):
      result.extend([e] * c)
    return result
s = Solution()
print(s.intersect(nums1 = [2,2,3,4,3], nums2 = [2,3,3,3, 4, 4]))