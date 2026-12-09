class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seenNum_inHash = set()

        for num in nums:
            if num in seenNum_inHash:
                return True
            else: 
                seenNum_inHash.add(num)

        return False