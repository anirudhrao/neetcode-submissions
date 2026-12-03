class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        if len(pattern) != len(s.split(" ")):
            return False
        string_list = s.split(" ")
        pattern_map = {}
        word_map = {}
        for i in range(len(pattern)):
            if pattern[i] in pattern_map and pattern_map[pattern[i]] != string_list[i]:
                return False
            if string_list[i] in word_map and word_map[string_list[i]] != pattern[i]:
                return False
            pattern_map[pattern[i]] = string_list[i]
            word_map[string_list[i]] = pattern[i]
        return True