class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        right_max = -1
        for each_letter in range(len(arr) - 1, -1, -1):
            current_letter = arr[each_letter]
            arr[each_letter] = right_max
            right_max = max(right_max, current_letter)
        return arr