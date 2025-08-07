class Solution(object):
  def nextGreatestLetter(self, letters, target):
    letters.append(target)
    new_list = list(set(letters))
    l = len(new_list)
    new_list.sort()
    if new_list.index(target) == l-1:
      return letters[0]
    else:
      return new_list[new_list.index(target)+1]

s = Solution()
print(s.nextGreatestLetter(["c","f","j"], target = "a"))