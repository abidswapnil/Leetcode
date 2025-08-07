class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
      map = {}
      
      for i in range(len(mat)):
        map[i] = mat[i].count(1)
      
      maxi = max(map.values())
      
      for j in map:
        if map[j] == maxi:
          return [j, maxi]