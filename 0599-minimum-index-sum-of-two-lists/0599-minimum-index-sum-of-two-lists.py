class Solution:
    def findRestaurant(self, list1, list2):
        index = {name: i for i, name in enumerate(list1)}
        best = float("inf")
        res = []
        for j, name in enumerate(list2):
            if name in index:
                total = index[name] + j
                if total < best:
                    best = total
                    res = [name]
                elif total == best:
                    res.append(name)
        return res
