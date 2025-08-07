class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        arr = []
        nums.sort(reverse=True)
        while nums:
          arr.append(nums.pop(-2))
          arr.append(nums.pop(-1))

        return arr  
