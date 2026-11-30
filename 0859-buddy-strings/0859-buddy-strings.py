
class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False

        if s == goal:
            return len(set(s)) < len(s)

        arr = []

        for i in range(len(s)):
            if s[i] != goal[i]:
                arr.append(i)

        if len(arr) != 2:
            return False

        i, j = arr

        return s[i] == goal[j] and s[j] == goal[i]