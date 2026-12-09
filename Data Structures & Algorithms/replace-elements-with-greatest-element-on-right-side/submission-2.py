class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        grt = -1

        for i in range(n-1, -1, -1):
            temp = arr[i]
            arr[i] = grt
            grt = max(grt, temp)

        return arr


