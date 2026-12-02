class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = ''

        for word in zip(*strs):
            if len(set(word)) == 1:
                result += word[0]
            else:
                break

        return result