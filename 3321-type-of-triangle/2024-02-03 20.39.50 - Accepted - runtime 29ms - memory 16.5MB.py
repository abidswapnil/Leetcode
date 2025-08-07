class Solution:
    def triangleType(self, nums: List[int]) -> str:
      l = len(set(nums))
      nums.sort()
      if nums[-1] >= sum(nums[:2]): return "none"
      if l == 1:return "equilateral"
      elif l == 2: return "isosceles"
      else: return "scalene"