"""
3. Longest Substring Without Repeating Characters

Original Problem
----------------
Given a string s, find the length of the longest substring without duplicate
characters.

Example 1:
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.

Example 2:
Input: s = "bbbbb"
Output: 1

Example 3:
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a
substring.

Constraints:
- 0 <= s.length <= 5 * 10^4
- s consists of English letters, digits, symbols and spaces.


难度
----
5/10

这题是滑动窗口入门经典题。难点在于区分 substring 和 subsequence：
substring 必须连续，subsequence 可以跳着选。


中文关键词
----------
longest substring without repeating characters:
无重复字符的最长子串；从字符串中找一段最长的连续字符，要求里面没有重复字符。

substring:
子串；字符串中连续的一段字符，不能跳着选。

duplicate characters:
重复字符；同一个字符在当前子串里出现了两次或更多次。

without repeating characters:
没有重复字符；当前子串里每个字符最多出现一次。

symbols and spaces:
符号和空格；这题输入不只包含字母数字，也可能包含标点符号和空格，它们都算字符。

sliding window:
滑动窗口；用 left 和 right 维护一段连续区间，区间向右扩张或收缩。


中文逻辑
--------
维护一个窗口 s[left ... right]，让窗口里始终没有重复字符。

用 set 保存当前窗口里有哪些字符。

right 每次处理一个新字符 s[right]。
如果 s[right] 不在窗口里，就直接加入窗口，然后更新最大长度。

如果 s[right] 已经在窗口里，说明加入它会导致重复。
这时就移动 left，把左边字符从 set 中删掉，直到 s[right] 不再重复。

然后再把 s[right] 加入窗口。


为什么不能遇到重复就清空
------------------------
例子：
s = "dvdf"

走到第二个 d 时，如果直接清空重新开始，后面只能得到 "df"，长度 2。
但正确答案是 "vdf"，长度 3。

所以遇到重复时，不是清空整个窗口，而是从左边一点点缩小，
只删到重复字符不再冲突为止。


例子
----
s = "abcabcbb"

窗口先扩张：
"a"
"ab"
"abc"

看到下一个 "a" 时，如果加入窗口会变成 "abca"，里面有两个 a。
所以移动 left，移出左边那个 a。
窗口变成 "bca"，继续合法，长度仍然是 3。

最终最大长度是 3。


常见错误
--------
1. 把子串 substring 理解成子序列 subsequence。
2. 遇到重复字符时直接清空窗口，导致漏掉答案。
3. 忘记空字符串时答案是 0。
4. 更新长度的位置写错，应该在窗口合法后更新。
5. 只判断字母，忘记空格和符号也算字符。


复杂度
------
时间复杂度：O(n)
每个字符最多被 right 加入窗口一次，也最多被 left 移出窗口一次。

空间复杂度：O(k)
k 是当前窗口中不同字符的数量，也可以理解为字符种类数量上限。


最终代码
--------
"""


class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        left = 0
        window = set()
        max_len = 0

        for right in range(len(s)):
            while s[right] in window:
                window.remove(s[left])
                left += 1

            window.add(s[right])
            current_len = right - left + 1
            max_len = max(max_len, current_len)

        return max_len
