class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
      edges = Counter(x for y in edges for x in y)
      ans = None
      maxi = 0
      
      for k, v in  edges.items():
        if v > maxi:
          ans = k
          maxi = v
      
      return ans