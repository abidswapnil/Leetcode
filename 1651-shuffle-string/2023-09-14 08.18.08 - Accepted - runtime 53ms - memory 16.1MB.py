class Solution:
  def restoreString(self, s: str, indices: list[int]) -> str:
    map = {}
    
    for i, j in zip(s, indices):
      map[j] = i
      
    return ''.join([map[i] for i in sorted(indices)])

s = Solution()
print(s.restoreString(s = "abc", indices = [0,1,2]))