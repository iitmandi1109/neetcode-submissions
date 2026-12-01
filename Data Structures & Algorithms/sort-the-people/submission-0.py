class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:

        c = list(zip(heights, names))
        c.sort(reverse=True)

        return [name for height, name in c]
        