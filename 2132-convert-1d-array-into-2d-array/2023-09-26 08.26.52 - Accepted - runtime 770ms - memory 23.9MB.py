class Solution:
  def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
    res = []
    
    for i in range(0,len(original), n):
      if m*n == len(original):
        col = original[i:i + n]
        res.append(col)
    return res
