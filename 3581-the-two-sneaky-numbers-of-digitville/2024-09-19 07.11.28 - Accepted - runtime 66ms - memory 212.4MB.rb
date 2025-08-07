# @param {Integer[]} nums
# @return {Integer[]}
def get_sneaky_numbers(nums)
    tal = nums.tally
    res = Array.new
    tal.each do |key, value|
        if value > 1
            res << key
        end
    end
    res
end