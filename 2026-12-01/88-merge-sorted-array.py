# 88. Merge Sorted Array (Easy)
# https://leetcode.com/problems/merge-sorted-array/
# Submission: https://leetcode.com/submissions/detail/2206857870/
# Result: Accepted 63/63, 0 ms, 19.4 MB (re-submit 2206857948 also Accepted)
# Date: 2026-12-01
#
# Merge from the back so we never overwrite unprocessed elements of nums1.

from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i, j, k = m - 1, n - 1, m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1


if __name__ == "__main__":
    s = Solution()
    nums1 = [1, 2, 3, 0, 0, 0]
    s.merge(nums1, 3, [2, 5, 6], 3)
    assert nums1 == [1, 2, 2, 3, 5, 6], nums1
    nums1 = [1]
    s.merge(nums1, 1, [], 0)
    assert nums1 == [1], nums1
    nums1 = [0]
    s.merge(nums1, 0, [1], 1)
    assert nums1 == [1], nums1
    print("All local tests passed")
