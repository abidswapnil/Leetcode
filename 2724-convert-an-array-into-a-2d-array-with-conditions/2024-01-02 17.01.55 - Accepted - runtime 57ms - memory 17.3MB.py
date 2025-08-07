class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
      m = defaultdict(int)
      for n in nums:
        m[n] += 1
      
      tmp, res = [], []
      
      while sum(m.values()) > 0:
        for k in m:
          if m[k] > 0:
            tmp.append(k)
            m[k] -= 1
        res.append(tmp)
        tmp = []
      
      return res