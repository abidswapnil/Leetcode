class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
      map = {}
      
      for x,y in zip(heights, names):
        map[x] = y
      
      heights.sort(reverse=True)
      
      for i in range(len(heights)):
        heights[i] = map[heights[i]]
      
      return heights