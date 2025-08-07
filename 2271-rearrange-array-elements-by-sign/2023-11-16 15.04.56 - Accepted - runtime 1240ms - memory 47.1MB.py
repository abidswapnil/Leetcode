class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
      p, n, res = [], [], []
      
      for num in nums:
        if num > 0:
          p.append(num)
        else:
          n.append(num)
      
      for i, j in zip(p,n):
        res.append(i)
        res.append(j)
    
      return res