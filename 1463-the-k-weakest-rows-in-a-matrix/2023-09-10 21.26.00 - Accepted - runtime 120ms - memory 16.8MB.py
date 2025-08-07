class Solution:
  def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
    map = {}
    o = []
    
    for i in range(len(mat)):
      map[i] = mat[i].count(1)
    
    res = list(dict(sorted(map.items(), key=lambda item: item[1])).keys())
    
    return res[0:k]

s = Solution()
print(s.kWeakestRows(mat =
[[1,1,0,0,0],
 [1,1,1,1,0],
 [1,0,0,0,0],
 [1,1,0,0,0],
 [1,1,1,1,1]],
k = 3))