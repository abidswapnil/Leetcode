class Solution:
  def combine(self, n: int, k: int) -> List[List[int]]:
    res = []
    
    def combine(i, n, k, ans):
      if len(ans) == k:
        res.append(ans.copy())
        return
      
      for j in range(i, n+1):
        ans.append(j)
        combine(j + 1, n, k, ans)
        ans.pop()
      
    
    combine(1, n, k, [])
    return res