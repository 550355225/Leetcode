"""
202. Happy Number

Original Problem
----------------
Write an algorithm to determine if a number n is happy.

A happy number is a number defined by the following process:

- Starting with any positive integer, replace the number by the sum of the
  squares of its digits.
- Repeat the process until the number equals 1 (where it will stay), or it
  loops endlessly in a cycle which does not include 1.
- Those numbers for which this process ends in 1 are happy.

Return true if n is a happy number, and false if not.

Example 1:
Input: n = 19
Output: true
Explanation:
1^2 + 9^2 = 82
8^2 + 2^2 = 68
6^2 + 8^2 = 100
1^2 + 0^2 + 0^2 = 1

Example 2:
Input: n = 2
Output: false

Constraints:
- 1 <= n <= 2^31 - 1


难度
----
3/10

这题的核心是：每一轮把当前数字替换成“各位数字的平方和”。
如果最后变成 1，就是快乐数；如果某个数字重复出现，说明进入循环，不可能到 1。


中文关键词
----------
happy number:
快乐数；一个数不断变成各位数字平方和，最终能变成 1 的数。

sum of the squares:
平方和；把每一位数字平方后再加起来。

digits:
数位；一个数字中的每一位，例如 19 的数位是 1 和 9。

repeat the process:
重复这个过程；不断把当前数字替换成各位数字平方和。

cycle:
环、循环；某个数字再次出现，说明后面会重复同样过程。

loops endlessly:
无限循环；过程一直在某几个数字之间重复，永远到不了 1。

ends in 1:
最终到达 1；快乐数的判断标准。

modulo:
取余；Python 中 % 可以取出数字除以 10 后的余数，也就是个位数。

integer division:
整数除法；Python 中 // 会只保留除法结果的整数部分。


本题推荐代码用法
----------------
这题推荐使用 set 记录已经出现过的数字：

seen = set()

set 是用来保存不重复元素的集合，并且可以快速判断一个数字以前有没有出现过。

例如：

seen = set()
seen.add(19)
seen.add(82)

判断时：

19 in seen  # True
68 in seen  # False

这题为什么用 set：
如果某个数字第二次出现，说明后面的变化过程会完全重复，已经进入循环。
只要进入循环并且没有到 1，就可以返回 False。

这题还需要拆出一个数字的每一位，常用：

digit = n % 10
n = n // 10

% 10 是取个位数。
// 10 是去掉个位数，不会四舍五入。

例如：

n = 123

第 1 轮：
digit = 123 % 10 = 3
n = 123 // 10 = 12

第 2 轮：
digit = 12 % 10 = 2
n = 12 // 10 = 1

第 3 轮：
digit = 1 % 10 = 1
n = 1 // 10 = 0

这样就把 123 的每一位都取出来了。


中文逻辑
--------
外层循环负责不断生成新的数字 n。

每一轮开始时：
1. 如果 n == 1，说明是快乐数，返回 True。
2. 如果 n 已经在 seen 里，说明进入循环，返回 False。
3. 否则，把 n 加入 seen。
4. 计算 n 的各位数字平方和，存到 total。
5. 把 n 更新成 total，进入下一轮。

以内层循环计算平方和：

total = 0

while n > 0:
    digit = n % 10
    total += digit * digit
    n = n // 10

每次只取当前最后一位 digit，但 while 会一直运行，直到所有位都取完。

例如 n = 19：

第 1 次取 digit = 9，total = 81，n 变成 1。
第 2 次取 digit = 1，total = 82，n 变成 0。

内层循环结束后，n 已经被除到 0。
所以要写：

n = total

意思是把新算出来的平方和作为下一轮的数字。
不能写 total = n，因为 total 是新结果，不是原来的 n。


常见错误
--------
1. 以为 digit 只取了一位。实际上 while n > 0 会不断取最后一位，直到所有位都取完。
2. 把整个 n 平方，而不是每一位 digit 分别平方。
3. 误以为 // 10 会四舍五入。对正整数来说，// 10 可以理解成直接去掉个位。
4. 忘记用 seen 记录出现过的数字，导致遇到非快乐数时无限循环。
5. 内层循环结束后忘记写 n = total，导致外层无法继续处理新的数字。


复杂度
------
时间复杂度：通常可以看作 O(log n) 级别的每轮拆位，并且数字会很快进入小范围。
在 LeetCode 中，这个方法可以稳定通过。

空间复杂度：O(k)
k 是过程中出现过的不重复数字数量，用 set 保存。


最终代码
--------
"""


class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        seen = set()

        while n != 1:
            if n in seen:
                return False

            seen.add(n)

            total = 0
            while n > 0:
                digit = n % 10
                total += digit * digit
                n = n // 10

            n = total

        return True
