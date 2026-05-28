"""
274. H-Index

Original Problem
----------------
Given an array of integers citations where citations[i] is the number of
citations a researcher received for their i-th paper, return the researcher's
h-index.

According to the definition of h-index on Wikipedia: The h-index is defined
as the maximum value of h such that the given researcher has published at
least h papers that have each been cited at least h times.

Example 1:
Input: citations = [3,0,6,1,5]
Output: 3
Explanation: [3,0,6,1,5] means the researcher has 5 papers in total and each
of them had received 3, 0, 6, 1, 5 citations respectively.
Since the researcher has 3 papers with at least 3 citations each and the
remaining two with no more than 3 citations each, their h-index is 3.

Example 2:
Input: citations = [1,3,1]
Output: 1

Constraints:
- n == citations.length
- 1 <= n <= 5000
- 0 <= citations[i] <= 1000


难度
----
5/10

这题的代码不算长，但题目定义比较绕。
关键是理解 h-index 的两个条件：

- 至少有 h 篇论文。
- 这 h 篇论文中，每一篇的引用次数都至少是 h。

最后要返回满足条件的最大 h。


中文关键词
----------
citations:
引用次数；论文被其他文章引用的次数。

researcher:
研究人员；这题里指发表论文的人。

paper:
论文；这题里数组中的每个元素对应一篇论文。

received:
收到、获得；这题里表示某篇论文获得了多少次引用。

h-index:
h 指数；表示至少有 h 篇论文，每篇都至少被引用 h 次。

published:
发表；这题里表示研究人员发表了论文。

at least:
至少；大于或等于某个数量。

remaining:
剩余的；这题例子里表示不满足高引用条件的其他论文。


中文逻辑
--------
题目给一个数组 citations。
每个元素代表一篇论文的引用次数。

例如：

citations = [3, 0, 6, 1, 5]

表示一共有 5 篇论文：

- 第 1 篇引用 3 次。
- 第 2 篇引用 0 次。
- 第 3 篇引用 6 次。
- 第 4 篇引用 1 次。
- 第 5 篇引用 5 次。

h-index 的定义是：

找最大的 h，使得至少有 h 篇论文，每篇引用次数都大于等于 h。

比如 h = 3：

引用次数大于等于 3 的论文有 3, 6, 5。
一共有 3 篇，满足“至少有 3 篇论文，每篇引用次数都大于等于 3”。
所以 h = 3 成立。

再试 h = 4：

引用次数大于等于 4 的论文只有 6, 5。
只有 2 篇，不够 4 篇。
所以 h = 4 不成立。

因此答案是 3。


方法一：按定义从大到小检查
--------------------------
你的想法是：

1. 找一个可能的 h。
2. 数一数有多少篇论文的引用次数大于等于 h。
3. 如果数量大于等于 h，这个 h 就成立。
4. 从大到小找，第一个成立的 h 就是答案。

这个想法是正确的，因为它直接套用了 h-index 的定义。

但它不是最佳解法。

第一，h 不需要从最大引用次数开始。

例如：

citations = [100, 100, 100]

最大引用次数是 100，但总共只有 3 篇论文。
h-index 最大不可能超过 3，因为定义要求“至少有 h 篇论文”。

所以 h 的上限应该是论文总数 n，而不是 max(citations)。

第二，如果每试一个 h，都重新遍历数组数一遍，最坏会比较多次。
如果有 n 篇论文，最多尝试 n 个 h。
每个 h 又扫描 n 篇论文，时间复杂度是 O(n^2)。

这个方法容易理解，但不是最优。


方法二：桶计数，最佳常见解法
----------------------------
最佳常见解法是桶计数。

核心观察：

h-index 最大不会超过论文总数 n。

如果有 n 篇论文，就准备 n + 1 个桶：

bucket[0], bucket[1], bucket[2], ..., bucket[n]

含义是：

- bucket[0]：引用 0 次的论文有几篇。
- bucket[1]：引用 1 次的论文有几篇。
- bucket[2]：引用 2 次的论文有几篇。
- ...
- bucket[n]：引用次数大于等于 n 的论文有几篇。

为什么最后一个桶是“大于等于 n”？

因为 h-index 最大就是 n。
如果某篇论文引用了 100 次，但总共只有 5 篇论文，
它对 h-index 的贡献和“引用至少 5 次”一样。
所以超过 n 的引用次数都放进 bucket[n]。

例如：

citations = [3, 0, 6, 1, 5]
n = 5

先创建：

bucket = [0, 0, 0, 0, 0, 0]

这里 bucket = [0] * (n + 1)，意思是创建一个长度为 n + 1 的列表，
每个位置的初始值都是 0。

逐个放入桶：

- 3 放进 bucket[3]。
- 0 放进 bucket[0]。
- 6 >= 5，放进 bucket[5]。
- 1 放进 bucket[1]。
- 5 >= 5，放进 bucket[5]。

最后：

bucket = [1, 1, 0, 1, 0, 2]

含义是：

- 引用 0 次的论文有 1 篇。
- 引用 1 次的论文有 1 篇。
- 引用 2 次的论文有 0 篇。
- 引用 3 次的论文有 1 篇。
- 引用 4 次的论文有 0 篇。
- 引用大于等于 5 次的论文有 2 篇。

然后从右往左累加。

为什么从右往左？

因为我们要找最大的 h。
从 h = n 开始检查，第一次满足条件的 h 就是答案。

如果 n = 5：

range(5, -1, -1) 会依次得到：

5, 4, 3, 2, 1, 0

这里第二个参数是 -1，是因为 Python 的 range 不包含结束值。
所以写到 -1，实际最后一个会取到 0。

从右往左累加 count：

- h = 5，count = bucket[5] = 2。
  引用次数大于等于 5 的论文有 2 篇，2 < 5，不成立。

- h = 4，count = bucket[5] + bucket[4] = 2。
  引用次数大于等于 4 的论文有 2 篇，2 < 4，不成立。

- h = 3，count = bucket[5] + bucket[4] + bucket[3] = 3。
  引用次数大于等于 3 的论文有 3 篇，3 >= 3，成立。

所以答案是 3。

注意判断条件是：

count >= h

意思是：

引用次数大于等于 h 的论文数量，至少有 h 篇。

不要写反成 h >= count。


复杂度
------
方法一按定义检查：

- 时间复杂度：O(n^2)
- 空间复杂度：O(1)

方法二桶计数：

- 时间复杂度：O(n)
- 空间复杂度：O(n)

桶计数是这题的最佳常见解法。


常见错误
--------
1. 把 h 的上限当成 max(citations)。
   h-index 最大不会超过论文总数 n。

2. 不理解 bucket = [0] * (n + 1)。
   它是在创建一个长度为 n + 1 的列表，每个位置初始值都是 0。

3. 忘记把 citation >= n 的论文都放进 bucket[n]。
   因为超过 n 的引用次数，对 h-index 来说都可以统一看成“至少 n 次”。

4. 把判断条件写反。
   应该是 count >= h，不是 h >= count。

5. 变量名太像导致混乱。
   bucket 是桶数组，count 是当前累计的论文数量。


最终代码
--------
"""


class Solution(object):
    def hIndex(self, citations):
        """
        :type citations: List[int]
        :rtype: int
        """
        n = len(citations)
        bucket = [0] * (n + 1)

        for c in citations:
            if c >= n:
                bucket[n] += 1
            else:
                bucket[c] += 1

        count = 0

        for h in range(n, -1, -1):
            count += bucket[h]

            if count >= h:
                return h

        return 0
