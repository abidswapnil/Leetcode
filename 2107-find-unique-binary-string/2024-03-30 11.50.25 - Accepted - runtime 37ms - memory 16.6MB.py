class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
      res = ['0']*len(nums)
      temp = set()
      
      for num in nums:
        f = 0
        for i in range(len(res)):
          if not f and i not in temp and res[i] == num[i]:
            if res[i] == '0': res[i] = '1'
            else: res[i] = '0'
            f = 1
            temp.add(i)
            
      return ''.join(res)