class Solution:
  def smallestEqual(self, nums: List[int]) -> int:
    
    smol_idx = len(nums)
    
    for i in range(len(nums)):
      if i % 10 == nums[i]:
        idx = i
        smol_idx = min(idx, smol_idx)
    return -1 if smol_idx == len(nums) else smol_idx