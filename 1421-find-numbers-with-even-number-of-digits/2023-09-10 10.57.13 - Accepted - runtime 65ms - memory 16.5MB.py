class Solution:
  def findNumbers(self, nums: list[int]) -> int:
    def findLength(num):
      return len(list(str(num)))
    
    c = 0
    
    for num in nums:
      c +=1 if not findLength(num) % 2 else 0
    
    return c

s = Solution()
print(s.findNumbers( nums = [555,901,482,1771]))