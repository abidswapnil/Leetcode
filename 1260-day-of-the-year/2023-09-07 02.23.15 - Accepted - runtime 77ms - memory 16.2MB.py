class Solution:
  def dayOfYear(self, date: str) -> int:
    m = {0: 0, 1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    
    lst = date.split('-')
    Y, M, D = [int(num) for num in lst]
    
    day = 0
    
    if M <= 2:
      return (m[M - 1] * (M - 1)) + D
    
    for i in range(1, M):
      day += m[i]
    if Y == 1900 or Y == 2000:
      if Y % 400 == 0:
        return day + D + 1
    elif Y % 4 == 0:
      return day + D + 1
    
    return day + D


s = Solution()
print(s.dayOfYear(date="1900-05-02"))
