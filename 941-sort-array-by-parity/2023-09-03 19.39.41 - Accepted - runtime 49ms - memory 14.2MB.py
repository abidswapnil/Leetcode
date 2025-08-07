class Solution(object):
  def sortArrayByParity(self, nums):
    answer = []
    for num in nums:
      if num % 2 == 0:
        answer.append(num)
    
    for num in nums:
      if num % 2 != 0:
        answer.append(num)
        
    return answer
  
s = Solution()
print(s.sortArrayByParity(nums = [3,1,2,4]))