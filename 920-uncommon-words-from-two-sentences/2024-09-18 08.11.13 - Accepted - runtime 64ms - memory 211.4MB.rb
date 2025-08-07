# @param {String} s1
# @param {String} s2
# @return {String[]}
def uncommon_from_sentences(s1, s2)
    hashmap, set = Hash.new, Set.new
    (s1 + ' ' + s2).split.each do |i|
        hashmap[i] = hashmap.fetch(i, 0) + 1
        if hashmap[i] > 1 or set.include?(i)
            hashmap.delete(i)
            set << i
        end
    end
    hashmap.keys
end
