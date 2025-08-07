class Solution(object):
  def sortArrayByParityII(self, nums):
    e = []
    o = []
    answer = []
    for num in nums:
      if num%2 == 0:
        e.append(num)
      else:
        o.append(num)
        
    for i in range(len(nums)):
      if i%2==0:
        answer.append(e.pop())
      else:
        answer.append(o.pop())
    return answer
    
    
s = Solution()
print(s.sortArrayByParityII(nums = [2,3]))

# 0 1 2 3 4 5  6  7 8
# 1 3 5 7 2 6 12 10 4