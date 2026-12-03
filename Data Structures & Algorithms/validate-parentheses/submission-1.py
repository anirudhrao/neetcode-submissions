class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracket_map = {"{": "}", "[":"]", "(":")"}
        for char in s:
            if char in ["[", "{", "("]:
                stack.append(char)
            elif char in ["]", "}", ")"]:
                try:
                    val = stack.pop()
                except:
                    return False
                if bracket_map[val] != char:
                    return False
        return len(stack) == 0