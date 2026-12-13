from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs: # for each string
            count = [0]*26 #initialize a-z as 0-25
            for c in s: # for each letter in a string
                count[ord(c) - ord("a")] += 1 # calculate index by using ord
            res[tuple(count)].append(s) # Append the string to count list
        return list(res.values())
