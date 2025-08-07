# @param {Integer[]} skill
# @return {Integer}
def divide_players(skill)
   skill.sort!
   res, prev = 0, nil

   i, j = 0, skill.length - 1

   while i < j
     summ = skill[i] + skill[j]
     if prev and prev != summ
       return -1
     end
     res += skill[i]*skill[j]
     prev = summ
     i += 1
     j -= 1
   end
   res
    
end