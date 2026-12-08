'''
two strings the same if same length and same number of chars in any order

if two strings are not same length return false
use hashmap to track char freq count for one string
iterate through the other string and reduce char freq count
if char freq count == 0 then del hashmap element
check length of hashmap and return true if 0

runtime: O(s) + O(t)
space: O(s) due to hashmap
'''
from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        char_freq_count = defaultdict(int)
        for char in s:
            char_freq_count[char] += 1
        
        for char in t:
            if char not in char_freq_count:
                return False
            char_freq_count[char] -= 1
            if char_freq_count[char] == 0:
                del char_freq_count[char]


        return len(char_freq_count) == 0

'''
s='racecar' t='carrace'

{}

True
'''