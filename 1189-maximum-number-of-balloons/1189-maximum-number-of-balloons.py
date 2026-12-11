class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d = {}

        for ch in text:
            d[ch] = d.get(ch, 0) + 1

        return min(
            d.get('b', 0),
            d.get('a', 0),
            d.get('l', 0) // 2,
            d.get('o', 0) // 2,
            d.get('n', 0)
        )