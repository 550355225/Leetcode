"""
125. Valid Palindrome

Original Problem
----------------
A phrase is a palindrome if, after converting all uppercase letters into
lowercase letters and removing all non-alphanumeric characters, it reads the
same forward and backward. Alphanumeric characters include letters and
numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

Example 1:
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

Example 2:
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.

Example 3:
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric
characters. Since an empty string reads the same forward and backward, it is a
palindrome.


难度
----
2/10

这题本身不难，核心是先理解题目不是直接判断原字符串，而是要先清洗：
1. 大写字母统一变小写。
2. 只保留字母和数字。
3. 再判断正着读和反着读是否一样。


中文关键词
----------
palindrome:
回文；正着读和反着读都一样的字符串。

phrase:
短语、句子片段；这题里指输入的整段字符串。

converting:
转换；这题里表示把大写字母变成小写字母。

uppercase letters:
大写字母；例如 A、B、C。

lowercase letters:
小写字母；例如 a、b、c。

alphanumeric:
字母或数字；包括 a-z、A-Z、0-9，不包括空格、逗号、冒号等符号。

non-alphanumeric characters:
非字母数字字符；不是字母也不是数字的字符，例如空格、标点符号。

forward and backward:
正向和反向；这题里表示从左到右读和从右到左读。

isalnum:
Python 字符串方法；判断一个字符是不是字母或数字。

lower:
Python 字符串方法；把大写字母转换成小写字母。

slice:
切片；Python 中用 [::-1] 可以快速得到字符串的反转结果。

regular expression / regex:
正则表达式；用一种模式批量匹配字符串里的字符。

re.sub:
Python 正则替换函数；可以把匹配到的字符替换成指定内容。


中文逻辑
--------
你的原始想法是对的：
把字符串正着读一遍，再倒着读一遍，新建一个字符串，对比两者是否相同。

但是这题不能直接反转原始 s，因为题目要求先忽略大小写和标点符号。

比如：
s = "A man, a plan, a canal: Panama"

原字符串里有大写 A、空格、逗号、冒号。
直接反转当然不相等。

先清洗后得到：
"amanaplanacanalpanama"

这个字符串反转后还是它自己，所以返回 True。


方法一：手动清洗 + 反转比较
--------------------------
这是最适合初学时掌握的方法。

准备一个列表 cleaned，用来保存清洗后的字符。

遍历 s 中每个字符 ch：
1. 如果 ch.isalnum() 为 True，说明它是字母或数字，可以保留。
2. 把 ch.lower() 加入 cleaned，保证大小写统一。

遍历结束后：
1. 用 "".join(cleaned) 得到清洗后的字符串。
2. 用 cleaned == cleaned[::-1] 判断是否回文。

为什么用列表再 join，而不是 cleaned += ch？
因为 Python 字符串不可变，循环中不断 += 会频繁创建新字符串。
用列表 append，最后一次 join，通常更稳定也更快。


方法二：正则表达式清洗 + 反转比较
--------------------------------
有些快答案会这样写：

import re
s = s.lower()
res = re.sub(r"[^a-z0-9]", "", s)
return res == res[::-1]

r"[^a-z0-9]" 的含义：
- a-z 表示小写字母。
- 0-9 表示数字。
- [^...] 表示不属于括号里的内容。

所以它匹配的是：
所有不是小写字母、也不是数字的字符。

re.sub(r"[^a-z0-9]", "", s) 的意思是：
把这些不需要的字符全部替换成空字符串，也就是删除。

它快的原因是 lower、re.sub、切片反转很多工作由 Python 底层优化完成。
不过刚学习时，方法一更容易理解，也更适合掌握题目本质。


常见错误
--------
1. 直接反转原始 s 比较。
   这样会被空格、标点和大小写影响。

2. 忘记把大写转小写。
   "A" 和 "a" 在原始比较中不是同一个字符。

3. 忘记保留数字。
   题目说 alphanumeric 包括 letters and numbers，数字也要参与判断。

4. 把空字符串判断成 False。
   清洗后为空字符串时，正反读一样，应该返回 True。

5. 循环拼接字符串导致效率差。
   基础写法可以用列表 append，最后 join。


复杂度
------
时间复杂度：O(n)
n 是字符串 s 的长度。清洗和反转都与字符串长度成线性关系。

空间复杂度：O(n)
需要保存清洗后的字符串。


最终代码
--------
"""


class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        # cleaned_chars 保存清洗后的字符。
        # 这里只保留字母和数字，并且统一转成小写。
        cleaned_chars = []

        for ch in s:
            # isalnum() 判断 ch 是否是字母或数字。
            # 空格、逗号、冒号等符号会被跳过。
            if ch.isalnum():
                cleaned_chars.append(ch.lower())

        # 把字符列表拼成一个清洗后的字符串。
        cleaned = "".join(cleaned_chars)

        # cleaned[::-1] 表示 cleaned 的反转字符串。
        # 如果正着读和反着读一样，就是回文。
        return cleaned == cleaned[::-1]
