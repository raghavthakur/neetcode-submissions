'''
list of numbers
nums[i] + nums[j] == target
i != j

[3,4,5,6] target=7
[0,1]

assume nums is not in sorted order
assume return indicies in any order

sort nums
left index
right index
while left < right
check the sum of left + right == target return indicies
if sum < target then increase left
if sum > target then increase right


CANNOT SORT DUE TO BREAKING INDEX POSITIONS
Use compliment method
x + y = target
x = target - y

create hashmap of compliments

[5,3,4,5,6] target=7
[0,1]
'''

# runtime: O(nlogn) due to sort
# space: O(1)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_map = {}

        for index, value in enumerate(nums):
            comp = target - value
            if comp in nums_map:
                return [nums_map[comp], index]
            
            nums_map[value] = index
        
        return [-1,-1]

'''
[3,4,5,6] target=7


{3:0, 4:1, 5:2, 6:3}

4
3
'''



        