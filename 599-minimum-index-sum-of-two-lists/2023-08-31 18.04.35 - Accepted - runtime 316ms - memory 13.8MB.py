class Solution(object):
  def findRestaurant(self, list1, list2):
    common = [word for word in list1 if word in list2]

    if len(common) == 1:
      return common

    least_index_sum = min(list2.index(word) + list1.index(word) for word in common)

    return [word for word in common if list1.index(word) + list2.index(word) == least_index_sum]

s = Solution()
print(s.findRestaurant(list1 = ["happy","sad","good"], list2 = ["sad","happy","good"]))