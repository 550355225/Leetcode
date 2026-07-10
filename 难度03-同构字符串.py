"""
205. Isomorphic Strings

Original Problem
----------------
Given two strings s and t, determine if they are isomorphic.

Two strings s and t are isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while
preserving the order of characters. No two characters may map to the same
character, but a character may map to itself.

Example 1:
Input: s = "egg", t = "add"
Output: true

Example 2:
Input: s = "foo", t = "bar"
Output: false

Example 3:
Input: s = "paper", t = "title"
Output: true

Constraints:
- 1 <= s.length <= 5 * 10^4
- t.length == s.length
- s and t consist of any valid ascii character.


难度
----
3/10

这题的核心是判断两个字符串之间是否存在稳定的一一映射关系。
同一个字符必须永远映射到同一个字符，不同字符也不能映射到同一个字符。


中文关键词
----------
isomorphic:
同构的；这题里表示两个字符串的字符替换关系保持一致，可以按同一种映射变成对方。

determine:
判断、确定；题目里表示要返回两个字符串是否满足同构关系。

replaced:
被替换；这题里表示 s 中的字符可以替换成另一个字符来得到 t。

preserving:
保持；preserving the order 表示替换字符时不能改变字符原来的顺序。

map:
映射；这题里表示一个字符固定对应到另一个字符，例如 e -> a。

map to itself:
映射到自己；一个字符可以保持不变，例如 a -> a。

valid ascii character:
有效 ASCII 字符；这题里 s 和 t 不只可能是小写字母，也可能包含其他 ASCII 字符。


本题推荐代码用法
----------------
这题推荐使用两个字典记录双向映射：

s_to_t = {}
t_to_s = {}

s_to_t 用来检查：
s 里的同一个字符不能映射到 t 里的不同字符。

t_to_s 用来检查：
t 里的同一个字符不能被 s 里的两个不同字符共同使用。

遍历两个字符串时推荐使用 zip：

for a, b in zip(s, t):
    ...

zip 是用来把多个可遍历对象按相同位置同步遍历的工具。
例如：

a = [1, 2, 3]
b = ["x", "y", "z"]

for x, y in zip(a, b):
    print(x, y)

每一轮会得到：
- 第 1 轮：1, "x"
- 第 2 轮：2, "y"
- 第 3 轮：3, "z"

放到这题里，zip(s, t) 就是每一轮同时拿出 s 当前字符和 t 同位置字符，
然后检查这两个字符的映射关系是否冲突。


中文逻辑
--------
每次同时看 s 和 t 同位置的两个字符：

a 表示 s 当前字符。
b 表示 t 当前字符。

如果 a 以前已经出现过，就检查它以前记录的映射是不是 b。
如果以前 a -> x，现在又要求 a -> y，就说明同一个字符想映射到不同字符，
返回 False。

同时还要反过来检查 b：
如果 b 以前已经被别的字符映射过，现在又想让 a 映射到 b，也要返回 False。

例如：
s = "ab"
t = "cc"

只看正向会得到：
a -> c
b -> c

正向字典不会发现问题，因为 a 和 b 都是第一次出现。
但题目不允许两个不同字符映射到同一个字符，所以必须用反向字典发现：
c 先被 a 使用，后来又要被 b 使用，这就冲突了。


常见错误
--------
1. 只用一个字典，只检查 s -> t，漏掉多个 s 字符映射到同一个 t 字符的情况。
2. 把这题当成字符计数题。字符数量相同不代表映射关系正确。
3. 忘记字符可以映射到自己，例如 a -> a 是合法的。
4. 题目说的是任意有效 ASCII 字符，不要只按 a-z 的 26 个小写字母处理。


复杂度
------
时间复杂度：O(n)
只需要同时遍历一遍 s 和 t。

空间复杂度：O(n)
最坏情况下，每个字符都可能形成一条映射关系。


最终代码
--------
"""


class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        s_to_t = {}
        t_to_s = {}

        for a, b in zip(s, t):
            if a in s_to_t:
                if s_to_t[a] != b:
                    return False
            else:
                s_to_t[a] = b

            if b in t_to_s:
                if t_to_s[b] != a:
                    return False
            else:
                t_to_s[b] = a

        return True
