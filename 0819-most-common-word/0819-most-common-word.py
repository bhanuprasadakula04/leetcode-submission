class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:

        paragraph = paragraph.lower()

        for ch in "!?',;.":
            paragraph = paragraph.replace(ch, " ")

        words = paragraph.split()

        common = {}

        for word in words:
            if word not in banned:
                common[word] = common.get(word, 0) + 1

        return max(common, key=common.get)