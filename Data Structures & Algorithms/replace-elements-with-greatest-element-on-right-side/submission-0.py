class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        l = len(arr)
        for i in range(l):
            grt = 0
            for j in range(i+1, l):
                grt = max(grt, arr[j])
            if i == l-1:
                grt = -1
            arr[i] = grt
        return arr
