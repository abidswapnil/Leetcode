class Solution:
    def divideArray(self, nums: List[int], k: int) -> List[List[int]]:
      nums.sort()
      res, temp, diff = [], [], 0
      
      if len(nums)%3: return []
      for i in range(len(nums)):
        if temp:
          if len(temp) < 3:
            diff += nums[i] - temp[-1]
            if diff <=k:
              temp += [nums[i]]
            else: return []
          else:
            res += [temp]
            temp = []
            diff = 0
            temp += [nums[i]]
        else:
          temp += [nums[i]]
      
      res += [temp]
      
      return res

