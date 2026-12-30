# 30. Substring with Concatenation of All Words
# https://leetcode.com/problems/substring-with-concatenation-of-all-words/
# Difficulty: Hard | Date: 2026-12-28 (extra problem; classic
#   sequence, next after 29)
# Result: Accepted 183/183, 28 ms on 2026-12-30 (queued from 28 Dec)
# Submission: https://leetcode.com/problems/substring-with-concatenation-of-all-words/submissions/2227711022/
#
# Idea: all words have equal length w. For each offset in [0, w),
# slide a window over word-sized chunks, keeping counts of words in
# the window; shrink from the left whenever a word exceeds its needed
# count. When the window holds exactly len(words) valid words, record
# its start. O(n) chunk steps overall.

from collections import Counter
from typing import List


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []
        w = len(words[0])
        k = len(words)
        need = Counter(words)
        res = []
        for offset in range(w):
            window = Counter()
            left = offset
            count = 0
            i = offset
            while i + w <= len(s):
                word = s[i:i + w]
                if word in need:
                    window[word] += 1
                    count += 1
                    while window[word] > need[word]:
                        left_word = s[left:left + w]
                        window[left_word] -= 1
                        count -= 1
                        left += w
                    if count == k:
                        res.append(left)
                        left_word = s[left:left + w]
                        window[left_word] -= 1
                        count -= 1
                        left += w
                else:
                    window.clear()
                    count = 0
                    left = i + w
                i += w
        return res
