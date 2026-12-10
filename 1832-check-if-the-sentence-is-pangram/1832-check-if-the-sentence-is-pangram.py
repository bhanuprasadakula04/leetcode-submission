class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        # val=set("abcdefghijklmnopqrstuvwxyz")
        if len(set(sentence))==26:
            return True
        else:
            return False