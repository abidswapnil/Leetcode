class Solution:
  def findCenter(self, edges: list[list[int]]) -> int:
    res = 0
    for i in range(len(edges)-1):
      res = set(edges[i]).intersection(set(edges[i+1]))
    return res.pop()
      
    
s = Solution()
print(s.findCenter(edges = [[1,2],[5,1],[1,3],[1,4]]))