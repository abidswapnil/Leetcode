class Solution:
    def haveConflict(self, event1: List[str], event2: List[str]) -> bool:
      event1 = [int(''.join(s.split(':'))) for s in event1]
      event2 = [int(''.join(s.split(':'))) for s in event2]
      
      return event1[0] <= event2[0] <= event1[1] or event1[0] <= event2[1] <= event1[1] or event2[0] <= event1[0] <= event2[1] or event2[0] <= event1[1] <= event2[1]