class Solution:
  def average(self, salary: list[int]) -> float:
    salary.sort()
    c,total = 0, 0
    for i in range(1, len(salary)-1):
      total += salary[i]
      c +=1
    
    return total/c
  
s = Solution()
print(s.average(salary = [1000,2000,3000]))