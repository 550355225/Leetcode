"""
68. Text Justification

Original Problem
----------------
Given an array of strings words and a width maxWidth, format the text such
that each line has exactly maxWidth characters and is fully left and right
justified.

You should pack your words in a greedy approach; that is, pack as many words
as you can in each line. Pad extra spaces ' ' when necessary so that each line
has exactly maxWidth characters.

Extra spaces between words should be distributed as evenly as possible. If the
number of spaces on a line does not divide evenly between words, the empty
slots on the left will be assigned more spaces than the slots on the right.

For the last line of text, it should be left-justified, and no extra space is
inserted between words.

Notes:
- A word is defined as a character sequence consisting of non-space characters
  only.
- Each word's length is guaranteed to be greater than 0 and not exceed
  maxWidth.
- The input array words contains at least one word.

Example 1:
Input:
words = ["This", "is", "an", "example", "of", "text", "justification."]
maxWidth = 16

Output:
[
   "This    is    an",
   "example  of text",
   "justification.  "
]

Example 2:
Input:
words = ["What","must","be","acknowledgment","shall","be"]
maxWidth = 16

Output:
[
  "What   must   be",
  "acknowledgment  ",
  "shall be        "
]


难度
----
7/10

这题是 LeetCode Hard，但它不是靠很深的算法取胜，而是靠规则模拟细节。
对初学者来说，难点主要有三个：
1. 怎么判断当前行还能不能继续放下一个单词。
2. 一行结束后，怎么把空格尽可能平均地分到单词之间。
3. 最后一行和只有一个单词的行，要单独左对齐处理。


中文关键词
----------
text justification:
文本对齐；把单词排成固定宽度的多行文本，并按规则补空格。

maxWidth:
最大宽度；每一行最终必须正好有这么多个字符。

fully justified:
完全对齐；一行左右两边都贴齐，单词之间用额外空格撑满宽度。

left-justified:
左对齐；单词从左边开始放，单词之间只有一个空格，右边补空格。

greedy approach:
贪心方法；每一行尽可能多放单词，放不下时再换下一行。

pack:
装入、塞入；这题里表示每一行尽可能多放单词，直到再放下一个会超过 maxWidth。

pad:
填充、补齐；这题里表示用空格把一行补到正好 maxWidth 个字符。

distributed evenly:
尽可能平均分配；把空格分到单词之间，让每个间隔差不多一样宽。

empty slots:
空隙位置；单词和单词之间可以放空格的间隔。


中文逻辑
--------
这题可以拆成两个阶段：

第一阶段：贪心分行
从左到右遍历 words，把单词一个个放进当前行。

判断一个新单词能不能放入当前行时，要注意：
当前行已有单词长度 line_len 不包括空格。
如果当前行已经有 len(line) 个单词，那么加入新单词后，至少需要 len(line)
个空格。

例如：
line = ["This", "is"]
word = "an"

如果加入 an，最短形式是：
"This is an"

这里有 2 个空格，正好等于 len(line)。

所以判断条件是：
line_len + len(word) + len(line) <= maxWidth

如果成立，说明 word 能放进当前行。
如果不成立，说明当前行已经满了，要先结算当前行，再从 word 开始新的一行。

这里的“换行”不是在字符串里写 "\n"。
LeetCode 要返回的是 List[str]，所以每个字符串本身就是一行。
程序里的换行动作就是：
1. 把当前 line 整理成一个长度为 maxWidth 的字符串。
2. append 到 res。
3. 清空当前行，并把当前 word 放入新行。


第二阶段：格式化一行
当前行不是最后一行时，需要完全对齐。

假设：
line = ["example", "of", "text"]
maxWidth = 16

单词总长度：
7 + 2 + 4 = 13

总空格数：
total_spaces = 16 - 13 = 3

单词之间的间隔数：
gaps = 3 - 1 = 2

平均分：
base = total_spaces // gaps = 3 // 2 = 1
extra = total_spaces % gaps = 3 % 2 = 1

意思是：
每个间隔先放 1 个空格。
左边前 extra 个间隔，每个再多放 1 个空格。

所以：
第 0 个间隔放 2 个空格。
第 1 个间隔放 1 个空格。

结果是：
"example  of text"

这正好符合题目说的：如果空格不能平均分，左边的空隙要比右边多。


特殊情况
--------
1. 最后一行
最后一行不需要完全对齐，只需要左对齐。
也就是：
" ".join(line)
然后右边补空格到 maxWidth。

2. 当前行只有一个单词
这一行没有单词间隔，所以不能把空格分到中间。
只能把所有空格补到右边。


常见错误
--------
1. 判断能不能放入单词时忘记算最少空格。
   不能只看 line_len + len(word)，还要加上 len(line)。

2. 把最后一行也做成完全对齐。
   题目明确要求最后一行左对齐，单词之间只放一个空格。

3. 只有一个单词的行除以 gaps。
   一个单词时 gaps = 0，会导致除以 0，所以要提前单独处理。

4. 空格不能整除时，把多出来的空格放到右边。
   正确规则是多出来的空格优先给左边的间隔。

5. 忘记最后遍历结束后还要处理当前 line。
   for 循环只会在遇到放不下的新单词时结算旧行，最后一行需要循环结束后手动加入。


复杂度
------
时间复杂度：O(n * L)
n 是单词数量，L 是 maxWidth。每个单词会被处理一次，构造每一行字符串时也会花费对应长度。

空间复杂度：O(n * L)
返回结果本身需要保存所有行。除返回值外，临时空间主要是当前行的单词列表。


最终代码
--------
"""


class Solution(object):
    def fullJustify(self, words, maxWidth):
        """
        :type words: List[str]
        :type maxWidth: int
        :rtype: List[str]
        """
        # res 保存最终答案，每个字符串代表一行。
        res = []

        # line 保存当前这一行已经放入的单词。
        line = []

        # line_len 只记录当前行所有单词的总长度，不包括空格。
        line_len = 0

        for word in words:
            # 判断当前 word 能不能放进这一行。
            #
            # line_len: 当前行已有单词总长度。
            # len(word): 新单词长度。
            # len(line): 如果加入新单词，当前行至少需要的空格数。
            #
            # 例如 line = ["This", "is"]，再加入 "an" 时，
            # 最短形式是 "This is an"，中间有 2 个空格，
            # 正好等于加入前的 len(line)。
            if line_len + len(word) + len(line) <= maxWidth:
                line.append(word)
                line_len += len(word)
            else:
                # 放不下，说明当前行已经确定。
                # 先把当前行整理成完全对齐格式，再加入答案。
                res.append(self.build_line(line, line_len, maxWidth))

                # 重新开一行，从当前 word 开始。
                line = [word]
                line_len = len(word)

        # 最后一行必须左对齐：
        # 单词之间只放一个空格，剩余空格全部补在右边。
        last_line = " ".join(line)
        last_line += " " * (maxWidth - len(last_line))
        res.append(last_line)

        return res

    def build_line(self, line, line_len, maxWidth):
        # 这个函数只负责处理“非最后一行”。

        # 如果这一行只有一个单词，没有单词间隔可以分配空格，
        # 只能在右边补空格。
        if len(line) == 1:
            return line[0] + " " * (maxWidth - line_len)

        # gaps 表示单词之间的间隔数量。
        # 例如 3 个单词，就有 2 个间隔。
        gaps = len(line) - 1

        # total_spaces 表示这一行一共需要多少个空格。
        total_spaces = maxWidth - line_len

        # base 表示每个间隔至少分到多少个空格。
        base = total_spaces // gaps

        # extra 表示不能平均分完时，多出来的空格数量。
        # 这些多出来的空格要从左往右分。
        extra = total_spaces % gaps

        ans = ""

        for i in range(gaps):
            ans += line[i]

            # 当前间隔先放 base 个空格。
            spaces = base

            # 左边前 extra 个间隔，每个额外多放 1 个空格。
            if i < extra:
                spaces += 1

            ans += " " * spaces

        # 最后一个单词后面不需要再加中间空格。
        ans += line[-1]

        return ans
