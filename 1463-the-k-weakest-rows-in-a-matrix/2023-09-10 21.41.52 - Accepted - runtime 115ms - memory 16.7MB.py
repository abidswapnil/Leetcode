class Solution:
  def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
    map = {}
    o = []
    
    for i in range(len(mat)):
      map[i] = mat[i].count(1)
      
    res = sorted(map.values())
    
    for n in res:
      for m in list(map.items()):
        i, j = list(m)
        if n == j and i not in o:
          o.append(i)
    
    return o[0:k]

s = Solution()
print(s.kWeakestRows(mat =
[[1,1,0,0,0],
 [1,1,1,1,0],
 [1,0,0,0,0],
 [1,1,0,0,0],
 [1,1,1,1,1]],
k = 3))