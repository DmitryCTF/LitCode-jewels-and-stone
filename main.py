"""
jewels = "b"
stones = "BB"
chars1 = list(jewels)
chars2 = list(stones)
a = 0

for i in chars1:
    for j in chars2:
        if i == j:
            a += 1
print(a)

"""
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        count = 0
        self.jewels = jewels
        self.stones = stones
        for char in self.stones:
            if char in self.jewels:
                count += 1
        return count

jewels =("asdsasda")
stone = "bbbbbbbbbbAa"

sol = Solution()

print(sol.numJewelsInStones(jewels, stone))



