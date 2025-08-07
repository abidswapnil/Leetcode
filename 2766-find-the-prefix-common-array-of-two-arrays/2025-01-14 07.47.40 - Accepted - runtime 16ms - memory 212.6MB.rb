# @param {Integer[]} a
# @param {Integer[]} b
# @return {Integer[]}

def find_the_prefix_common_array(a, b)
  tmp = Set.new
  c_count = 0
  c = []
  a.size.times do |i|
    c_count += 1 if tmp.include?(a[i])
    tmp << a[i]
    c_count += 1 if tmp.include?(b[i])
    tmp << b[i]
    c << c_count
  end
  c

end