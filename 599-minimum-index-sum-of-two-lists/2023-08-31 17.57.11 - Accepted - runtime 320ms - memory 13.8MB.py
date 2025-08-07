class Solution(object):
  def findRestaurant(self, list1, list2):
    least_index_sum = float('inf')
    common = [word for word in list1 if word in list2]

    if len(common) == 1:
      return common

    for word in common:
      index_sum = list2.index(word) + list1.index(word)
      if index_sum < least_index_sum:
        least_index_sum = index_sum

    return [word for word in common if list1.index(word) + list2.index(word) == least_index_sum]

s = Solution()
print(s.findRestaurant(list1 = ["happy","sad","good"], list2 = ["sad","happy","good"]))