class Solution:
  def sumOfUnique(self, nums: list[int]) -> int:
    total = sum(nums)
    map = {}
    
    for i in nums:
      map[i] = map.get(i, 0) + 1
    
    for k,v in map.items():
      if v >= 2:
        total -=k*v
        
    return total

s = Solution()
print(s.sumOfUnique(nums = [1,2,3,2]))