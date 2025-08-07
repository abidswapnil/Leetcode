# @param {String} s1
# @param {String} s2
# @return {String[]}
def uncommon_from_sentences(s1, s2)
    s = s1 + ' ' + s2
    hashmap = Hash.new

    s.split.each do |i|
        hashmap[i] = hashmap.fetch(i, 0) + 1
    end

    ans = Array.new
    hashmap.each_key do |key|
        if hashmap[key] == 1
            ans << key
        end
    end
    ans
end
