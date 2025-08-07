class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
      meetings.sort()
      temp = [meetings[0]]

      for i in range(1, len(meetings)):
        start, end = meetings[i]

        if start > temp[-1][1]: temp.append(meetings[i])
        else: temp[-1] = [min(start, temp[-1][0]), max(end, temp[-1][1])]

      for start, end in temp:
        days -= end - start + 1

      return days 