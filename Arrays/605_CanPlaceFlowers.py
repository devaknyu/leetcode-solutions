"""
LeetCode 605: Can Place Flowers
https://leetcode.com/problems/can-place-flowers/

Problem:
You have a long flowerbed in which some of the plots are planted (1), and some are not (0).
However, flowers cannot be planted in adjacent plots.
Given an integer array `flowerbed` and an integer `n`, return True if `n` new flowers
can be planted without violating the no-adjacent-flowers rule, and False otherwise.

Approach:
- Pad the flowerbed with a 0 at both ends so the edges need no special handling.
- Traverse the padded array from left to right (skipping the padding).
- If the previous, current and next plots are all empty → plant a flower there
  (set it to 1) and decrement n.
- Planting greedily as early as possible never reduces the total we can plant.
- At the end, return True if n <= 0 (we planted at least n flowers).

Time Complexity: O(n)   (single pass through the flowerbed)
Space Complexity: O(n)  (padded copy of the flowerbed)
"""


from typing import List

class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        f = [0] + flowerbed + [0]

        for i in range(1, len(f) - 1):
            if f[i - 1] == 0 and f[i] == 0 and f[i + 1] == 0:
                f[i] = 1
                n -= 1
        return n <= 0

    # Example run for local testing
if __name__ == "__main__":
    print(Solution().canPlaceFlowers([1, 0, 0, 0, 1], 1))  # Output: True
    print(Solution().canPlaceFlowers([1, 0, 0, 0, 1], 2))  # Output: False
