class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
      res = ['0']*len(nums)
      temp = set()
      
      for num in nums:
        f = True
        for i in range(len(res)):
          if f and i not in temp and res[i] == num[i]:
            res[i] = '1' if res[i] == '0' else '1'
            f = False
            temp.add(i)
            
      return ''.join(res)