class Solution:
  def arrayRankTransform(self, arr: list[int]) -> list[int]:
    res = sorted(list(set(arr)))
    map = {j:i for i,j in enumerate(res)}
    return [map[num]+1 for num in arr]
  
s = Solution()
print(s.arrayRankTransform(arr = [37,12,28,9,100,56,80,5,12]))