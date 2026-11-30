class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        a = -1

        for i in range(len(arr)-1, -1, -1):
            r = arr[i]
            arr[i] = a
            a = max(r, a)

        return arr