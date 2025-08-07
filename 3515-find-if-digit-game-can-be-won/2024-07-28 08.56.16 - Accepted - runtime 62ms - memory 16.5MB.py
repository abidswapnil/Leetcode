class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        s, d = 0, 0
        for i in range(len(nums)):
            if nums[i] // 10:
              d += nums[i]
            else:
              s += nums[i]
        return s != d