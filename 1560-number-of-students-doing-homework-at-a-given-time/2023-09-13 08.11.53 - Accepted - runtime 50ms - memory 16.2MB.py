class Solution:
  def busyStudent(self, startTime: list[int], endTime: list[int], queryTime: int) -> int:
    c = 0
    for start, end in zip(startTime, endTime):
      if start <= queryTime <= end:
        c +=1
    return c
  
s = Solution()
print(s.busyStudent(startTime = [4], endTime = [4], queryTime = 4))