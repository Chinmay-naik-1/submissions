class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        l = len(arr)
        for i in range(l):
            grt = -1
            for j in range(i+1, l):
                grt = max(grt, arr[j])
            arr[i] = grt
        return arr
