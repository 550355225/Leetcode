"""
30. Substring with Concatenation of All Words

Original Problem
----------------
You are given a string s and an array of strings words. All the strings of
words are of the same length.

A concatenated string is a string that exactly contains all the strings of any
permutation of words concatenated.

Return an array of the starting indices of all the concatenated substrings in s.
You can return the answer in any order.

Example 1:
Input: s = "barfoothefoobarman", words = ["foo","bar"]
Output: [0,9]

Example 2:
Input: s = "wordgoodgoodgoodbestword", words = ["word","good","best","word"]
Output: []

Example 3:
Input: s = "barfoofoobarthefoobarman", words = ["bar","foo","the"]
Output: [6,9,12]

Constraints:
- 1 <= s.length <= 10^4
- 1 <= words.length <= 5000
- 1 <= words[i].length <= 30
- s and words[i] consist of lowercase English letters.


难度
----
8/10

这题比普通滑动窗口更难。窗口不是按一个字符移动，而是按一个单词长度移动。
同时 words 里可能有重复单词，所以不能只判断有没有出现过，而要判断出现次数是否完全匹配。


中文关键词
----------
same length:
相同长度；这题里 words 中每个单词长度都一样，所以可以按固定单词长度切分字符串。

concatenated string:
拼接字符串；把 words 里的所有单词按某种顺序首尾连在一起形成的字符串。

permutation:
排列；同一组单词换一种顺序，比如 ["foo", "bar"] 和 ["bar", "foo"] 是不同排列。

starting indices:
起始下标；满足条件的拼接子串在 s 中开始的位置。

exactly contains:
精确包含；这题要求窗口里刚好包含 words 中所有单词，数量也要一致，不能多也不能少。


中文逻辑
--------
先用 need 字典统计 words 中每个单词需要出现几次。

例如：
words = ["word", "good", "best", "word"]

need = {
    "word": 2,
    "good": 1,
    "best": 1
}

每个单词长度相同，记为 word_len。
合法子串总长度一定是：

total_len = word_len * len(words)

但有效起点不一定只从 0 开始。
如果 word_len = 3，需要检查三种切法：

0, 3, 6, 9, ...
1, 4, 7, 10, ...
2, 5, 8, 11, ...

所以外层要写：
for start in range(word_len)

每一组切法里，用滑动窗口维护当前看到的单词块。


窗口变量
--------
left:
当前窗口左边界。

right:
当前正在读取的单词块起点，每次增加 word_len。

window:
当前窗口里每个单词出现了几次。

count:
当前窗口里一共有几个合法单词块。


三种情况
--------
1. 当前 word 不在 need 里：
   说明这个 word 是非法单词。任何包含它的窗口都不可能合法。
   所以直接清空 window，count 归零，left 移到这个非法单词后面。

2. 当前 word 在 need 里：
   加入 window，count 加 1。

3. 当前 word 出现次数超过 need：
   说明窗口里这个 word 太多了。
   从左边不断移出单词，直到这个 word 的次数不超标。

当前面已经保证：
- window 里没有非法单词。
- 每个单词次数都不超过 need。

那么只要 count == len(words)，就说明当前窗口刚好包含所有需要的单词，
可以记录 left。


为什么不直接比较 window == need
-------------------------------
可以比较，但每次比较字典会更重。

这里用 count == word_count 是因为前面已经保证窗口中没有非法单词，也没有单词次数超标。
在这些前提下，如果窗口中的单词总数刚好等于 words 的数量，那 window 和 need 必然匹配。


例子
----
s = "barfoothefoobarman"
words = ["foo", "bar"]
word_len = 3

从 start = 0 切：
bar | foo | the | foo | bar | man

bar 合法，加入窗口。
foo 合法，窗口里有 2 个单词，等于 len(words)，记录 left = 0。
the 不在 words 里，窗口清空，从 the 后面重新开始。
foo 合法，加入窗口。
bar 合法，记录 left = 9。
man 非法，清空。

答案是 [0, 9]。


常见错误
--------
1. 以为 words 里不能有重复单词。实际上可以重复，并且次数必须匹配。
2. 只从下标 0 开始按 word_len 切，漏掉 start = 1、start = 2 等情况。
3. 遇到非法单词时只移动 left 一格，而不是清空当前切法下的窗口。
4. 某个单词次数超标时没有收缩窗口。
5. 把 count 理解成字符数量。这里 count 表示窗口里的单词块数量。


复杂度
------
时间复杂度：O(n)
按 word_len 分组扫描时，每个单词块在对应分组里最多进窗口一次、出窗口一次。

空间复杂度：O(m)
m 是 words 中不同单词的数量，用于 need 和 window 两个字典。


最终代码
--------
"""


class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        if not s or not words:
            return []

        word_len = len(words[0])
        word_count = len(words)
        total_len = word_len * word_count

        if len(s) < total_len:
            return []

        need = {}
        for word in words:
            need[word] = need.get(word, 0) + 1

        res = []

        for start in range(word_len):
            left = start
            window = {}
            count = 0

            for right in range(start, len(s) - word_len + 1, word_len):
                word = s[right:right + word_len]

                if word not in need:
                    window.clear()
                    count = 0
                    left = right + word_len
                    continue

                window[word] = window.get(word, 0) + 1
                count += 1

                while window[word] > need[word]:
                    left_word = s[left:left + word_len]
                    window[left_word] -= 1
                    count -= 1
                    left += word_len

                if count == word_count:
                    res.append(left)

        return res
