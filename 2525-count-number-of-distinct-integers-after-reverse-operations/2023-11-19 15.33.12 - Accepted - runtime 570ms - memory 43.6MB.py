class Solution:
    def countDistinctIntegers(self, nums: List[int]) -> int:
      nms = nums.copy()
      for n in nms:
        nums.append(int(str(n)[::-1]))
        
      return len(set(nums))