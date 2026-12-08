'''
[1,2,3,3]
true since 3 appears twice

[1,2,3,4]
false

numbers can be postive and negative
numbers are not in sorted order

sort the numbers and return true with one pass if next number is the same as current number
runtime: O(nlogn) due to sorting
space: O(1)

create a set and add the numbers with one pass if number is in set then return true otherwise false after iteration
runtime: O(n)
space: O(n) due to set
'''
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # set of nums
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False

'''
[1,2,3,3]
       i

{1,2,3}
return True
'''