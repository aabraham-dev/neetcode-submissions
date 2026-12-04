class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        right_max = -1
        n = len(arr)
        for i in range(n-1, -1, -1):
            current_element = arr[i]
            arr[i] = right_max
            right_max = max(right_max, current_element)

        return arr
            