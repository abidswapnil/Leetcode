class Solution:
  def canBeEqual(self, target: list[int], arr: list[int]) -> bool:
    return sorted(target) == sorted(arr)
    
s = Solution()
print(s.canBeEqual(target = [1,2,3,4], arr = [2,4,1,3]))
