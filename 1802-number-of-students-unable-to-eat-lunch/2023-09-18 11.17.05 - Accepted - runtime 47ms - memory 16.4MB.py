class Solution:
  def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
    i = 0
    if students.count(0) == sandwiches.count(0):
      return 0
    
    c = students.count(sandwiches[i])
    while c > 0:
      c = students.count(sandwiches[i])
      if students[i] != sandwiches[i]:
        students.append(students[i])
      else:
        sandwiches.pop(i)
      students.pop(i)
    
    return len(students)
      
s = Solution()
print(s.countStudents(students = [1,1,1,0,0,0,0,1], sandwiches = [0,0,0,0,1,1,0,0]))