"""
290. Word Pattern

Original Problem
----------------
Given a pattern and a string s, find if s follows the same pattern.

Here follow means a full match, such that there is a bijection between a
letter in pattern and a non-empty word in s. Specifically:

- Each letter in pattern maps to exactly one unique word in s.
- Each unique word in s maps to exactly one letter in pattern.
- No two letters map to the same word, and no two words map to the same letter.

Example 1:
Input: pattern = "abba", s = "dog cat cat dog"
Output: true

Example 2:
Input: pattern = "abba", s = "dog cat cat fish"
Output: false

Example 3:
Input: pattern = "aaaa", s = "dog cat cat dog"
Output: false

Constraints:
- 1 <= pattern.length <= 300
- pattern contains only lower-case English letters.
- 1 <= s.length <= 3000
- s contains only lowercase English letters and spaces ' '.
- s does not contain any leading or trailing spaces.
- All the words in s are separated by a single space.


难度
----
3/10

这题和 205. Isomorphic Strings 很像。区别是上一题是字符到字符的映射，
这题是 pattern 里的字符到 s 里的单词的映射。


中文关键词
----------
word pattern:
单词规律；这题里表示 pattern 里的字母和 s 里的单词要形成固定的一一对应关系。

follow:
遵循、符合；题目里表示字符串 s 是否符合 pattern 给出的规律。

full match:
完全匹配；pattern 中每个字母都要和 s 中每个单词一一对应，长度和映射都要匹配。

bijection:
双射、一一对应；一个 pattern 字母只能对应一个单词，一个单词也只能对应一个 pattern 字母。

non-empty word:
非空单词；s 中被空格分开的每个单词都至少有一个字符。

single space:
单个空格；题目保证单词之间只用一个空格分隔。


本题推荐代码用法
----------------
这题推荐先用 split 把句子拆成单词列表：

words = s.split()

split 是字符串方法，用来把一整句话按空格拆成多个单词。
例如：

s = "dog cat cat dog"
words = s.split()

得到：

["dog", "cat", "cat", "dog"]

然后用两个字典记录双向映射：

p_to_w = {}
w_to_p = {}

p_to_w 检查：
同一个 pattern 字母不能对应不同单词。

w_to_p 检查：
同一个单词不能被不同 pattern 字母共同使用。

遍历时用 zip：

for ch, word in zip(pattern, words):
    ...

zip 是用来把多个可遍历对象按同位置同步遍历的工具。
例如：

pattern = "abba"
words = ["dog", "cat", "cat", "dog"]

每一轮会得到：
- 第 1 轮：ch = "a", word = "dog"
- 第 2 轮：ch = "b", word = "cat"
- 第 3 轮：ch = "b", word = "cat"
- 第 4 轮：ch = "a", word = "dog"


中文逻辑
--------
先把 s 拆成 words。

如果 pattern 的长度和 words 的长度不一样，说明字母数量和单词数量对不上，
直接返回 False。

然后每次看一对：

ch 是 pattern 当前字母。
word 是 s 当前单词。

如果 ch 以前出现过，就检查它以前对应的单词是不是 word。
如果不是，说明同一个字母想对应两个不同单词，返回 False。

如果 word 以前出现过，就检查它以前对应的字母是不是 ch。
如果不是，说明两个不同字母想对应同一个单词，返回 False。

全部检查完都没有冲突，就返回 True。


常见错误
--------
1. 忘记用 s.split()，直接遍历原始字符串 s，导致遍历到的是字符而不是单词。
2. 写成 zip(pattern, s)，这会让 pattern 字母对应 s 里的单个字符，不是题目要求。
3. 忘记先判断 len(pattern) 和 len(words) 是否相等。
4. 只用一个字典，漏掉两个不同字母映射到同一个单词的情况。
5. 混淆 = 和 ==：记录映射时用 =，检查是否相等时用 == 或 !=。


复杂度
------
时间复杂度：O(n)
n 可以理解为单词数量，整体只需要拆分并遍历一次。

空间复杂度：O(n)
字典和 words 列表都可能随着输入变大。


最终代码
--------
"""


class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        words = s.split()

        if len(pattern) != len(words):
            return False

        p_to_w = {}
        w_to_p = {}

        for ch, word in zip(pattern, words):
            if ch in p_to_w:
                if p_to_w[ch] != word:
                    return False
            else:
                p_to_w[ch] = word

            if word in w_to_p:
                if w_to_p[word] != ch:
                    return False
            else:
                w_to_p[word] = ch

        return True
