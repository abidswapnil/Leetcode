class Solution:
  def findRelativeRanks(self, score):
    ranked_score = sorted(score)[::-1]
    medals = {0: "Gold Medal", 1: "Silver Medal", 2: "Bronze Medal"}
    return [medals[ranked_score.index(scr)] if ranked_score.index(scr) in medals else str(ranked_score.index(scr)+1) for scr in score ]

s = Solution()
print(s.findRelativeRanks(score = [5,4,3,2,1]))
#[3,4,8,9,10]