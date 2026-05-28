"""
12. Integer to Roman

Original Problem
----------------
Seven different symbols represent Roman numerals with the following values:

Symbol    Value
I         1
V         5
X         10
L         50
C         100
D         500
M         1000

Roman numerals are formed by appending the conversions of decimal place values
from highest to lowest. Converting a decimal place value into a Roman numeral
has the following rules:

- If the value does not start with 4 or 9, select the symbol of the maximal
  value that can be subtracted from the input, append that symbol to the
  result, subtract its value, and convert the remainder to a Roman numeral.
- If the value starts with 4 or 9 use the subtractive form representing one
  symbol subtracted from the following symbol, for example, 4 is 1 (I) less
  than 5 (V): IV and 9 is 1 (I) less than 10 (X): IX. Only the following
  subtractive forms are used: 4 (IV), 9 (IX), 40 (XL), 90 (XC), 400 (CD) and
  900 (CM).
- Only powers of 10 (I, X, C, M) can be appended consecutively at most 3 times
  to represent multiples of 10. You cannot append 5 (V), 50 (L), or 500 (D)
  multiple times. If you need to append a symbol 4 times use the subtractive
  form.

Given an integer, convert it to a Roman numeral.

Example 1:
Input: num = 3749
Output: "MMMDCCXLIX"
Explanation:
3000 = MMM as 1000 (M) + 1000 (M) + 1000 (M)
700 = DCC as 500 (D) + 100 (C) + 100 (C)
40 = XL as 10 (X) less of 50 (L)
9 = IX as 1 (I) less of 10 (X)

Example 2:
Input: num = 58
Output: "LVIII"
Explanation:
50 = L
8 = VIII

Example 3:
Input: num = 1994
Output: "MCMXCIV"
Explanation:
1000 = M
900 = CM
90 = XC
4 = IV

Constraints:
- 1 <= num <= 3999


难度
----
4/10

这题是中等题，但用表驱动贪心以后代码很短。
难点主要在罗马数字规则：不是所有“小符号放大符号前面”都合法，只有 6 个固定减法形式。


中文关键词
----------
integer to roman:
整数转罗马数字；把普通整数转换成罗马数字字符串。

roman numerals:
罗马数字；用 I、V、X、L、C、D、M 等符号表示数字。

append:
追加；把某个罗马数字符号接到结果字符串后面。

decimal place values:
十进制位值；比如个位、十位、百位、千位。

maximal value:
最大可用值；当前还不超过剩余数字的最大罗马数字值。

remainder:
余数；当前数字减去已经转换部分后剩下的值。

subtractive form:
减法形式；小符号放在大符号前面表示相减，比如 IV、IX、XL。

consecutively:
连续地；题目里表示 I、X、C、M 最多能连续出现三次。

multiples:
倍数；题目里表示 10 的倍数或某个符号重复后的数值。


中文逻辑
--------
题目给一个整数 num，范围是 1 到 3999。
我们要把它转换成罗马数字。

罗马数字的基本符号是：

I = 1
V = 5
X = 10
L = 50
C = 100
D = 500
M = 1000

普通情况下，从大到小能用哪个符号就用哪个。
例如 8：

8 = 5 + 1 + 1 + 1

所以结果是：

VIII

但是遇到 4 和 9 开头的数位时，要用固定减法形式：

4 = IV
9 = IX
40 = XL
90 = XC
400 = CD
900 = CM

注意不能随便造减法形式。
例如 49 不能写成 IL，而要写成：

40 + 9 = XL + IX = XLIX


你的原始思路
------------
你的思路是：

从大到小看 num 能不能被当前值处理。
先处理 1000，再处理 500，再处理 100，一直到 1。
每次处理完后，用余数继续往下处理。

这个方向是对的，本质就是贪心。

但要修正一个点：

不能只判断“余数大于较小字符”就使用减法形式。

罗马数字的减法形式是固定的，只有：

IV、IX、XL、XC、CD、CM

比如 8 不能写成 IIX，只能写成 VIII。
49 不能写成 IL，只能写成 XLIX。

所以最稳的做法是：把普通符号和特殊减法符号都放进同一张表里，从大到小匹配。


方法一：表驱动贪心，推荐提交
----------------------------
准备一张从大到小的表：

1000 -> M
900  -> CM
500  -> D
400  -> CD
100  -> C
90   -> XC
50   -> L
40   -> XL
10   -> X
9    -> IX
5    -> V
4    -> IV
1    -> I

然后从表的开头往后遍历。

对于每一个 value 和 symbol：

只要 num >= value，就把 symbol 加到结果后面，并且让 num -= value。

while 的作用是：

只要当前 value 还能用，就一直用。
直到 num 小于当前 value，才进入下一个更小的 value。

例如 8：

8 >= 5，追加 V，num = 3
3 < 5，进入下一个值
3 >= 1，追加 I，num = 2
2 >= 1，追加 I，num = 1
1 >= 1，追加 I，num = 0

结果是：

VIII


例子：1994
----------
num = 1994

1994 >= 1000，追加 M，num = 994
994 >= 900，追加 CM，num = 94
94 >= 90，追加 XC，num = 4
4 >= 4，追加 IV，num = 0

结果：

MCMXCIV


常见错误
--------
1. 漏掉 900、400、90、40、9、4 这些特殊值。
   这样会写出 DCCCC 或 VIIII 这类不规范结果。

2. 误以为所有小符号都能放在大符号前面。
   例如 IL、IC、XD 都不是合法写法。

3. 只用 if，不用 while。
   如果 num 是 3000，只用 if 只能加一个 M，应该用 while 加三个 M。

4. 把字符串拼接想成原地修改。
   result += symbol 可以用，但本质是生成新字符串；本题字符串很短，没问题。


最终 Python 解法
----------------
"""


class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        """
        pairs = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ]

        result = ""

        for value, symbol in pairs:
            while num >= value:
                result += symbol
                num -= value

        return result
