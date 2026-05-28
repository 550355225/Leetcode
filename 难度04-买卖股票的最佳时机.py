"""
121. Best Time to Buy and Sell Stock

Original Problem
----------------
You are given an array prices where prices[i] is the price of a given stock on
the i-th day.

You want to maximize your profit by choosing a single day to buy one stock and
choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot
achieve any profit, return 0.

Example 1:
Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6),
profit = 6 - 1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must
buy before you sell.

Example 2:
Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.

Constraints:
- 1 <= prices.length <= 10^5
- 0 <= prices[i] <= 10^4


难度
----
4/10

这题是简单题，但对初学者来说难点不在代码，而在思路转换：
不要固定某一天买入，再去比较后面每一天卖出；那样会变成双层循环，容易超时。
更好的角度是：固定“今天卖出”，只需要知道今天之前出现过的最低买入价。


中文关键词
----------
profit:
利润；这题里表示卖出价格减去买入价格后赚到的钱。

maximize:
最大化；让某个结果尽可能大，这题是让利润尽可能大。

transaction:
交易；这题里指一次买入加一次卖出。

single:
单个的；这题里表示只能选一天买入，不能买多次。

different day:
不同的一天；买入和卖出不能是同一天，而且卖出必须在买入之后。

future:
未来；这题里表示卖出的日期必须在买入日期之后。

achieve:
达到、实现；题目里表示最终能获得的最大利润。


中文逻辑
--------
题目给我们一个数组 prices，prices[i] 表示第 i 天股票的价格。
我们只能做一次交易：先选一天买入，再选未来某一天卖出。
目标是让利润最大。如果怎么交易都赚不到钱，就返回 0。

最直接的想法是双层循环：
第一层枚举买入日 buy，第二层枚举 buy 后面的卖出日 sell，然后计算
prices[sell] - prices[buy]。
这个想法逻辑上是对的，因为它确实检查了所有可能交易。
但是 prices.length 最大可以到 10^5，双层循环是 O(n^2)，最坏会计算非常多次，
LeetCode 会超时。

这题的优化思路是换一个角度：
不要问“如果我今天买，后面哪天卖最好”，而是问“如果我今天卖，前面哪天买最好”。

当我们从左到右遍历数组时，当前价格 price 可以看作今天的卖出价。
如果今天卖出，最好的买入价一定是今天之前见过的最低价格。
所以我们只需要维护两个变量：

- min_price：到当前这一天为止，见过的最低价格。
- max_profit：到当前这一天为止，能得到的最大利润。

每遍历一个 price，就做两件事：

1. 假设今天卖出，计算 profit = price - min_price。
   如果 profit 比 max_profit 更大，就更新 max_profit。

2. 看今天的 price 是否比 min_price 更低。
   如果更低，就更新 min_price，让它成为后面日期可能使用的买入价。

为什么不会漏掉比较？

因为每一天都会被当作“卖出日”检查一次。
当某一天作为卖出日时，我们没有把它和前面每一天逐个比较，
而是只和前面最低的价格比较。
这是安全的，因为对于同一个卖出价来说，买入价越低，利润越大。
如果最低买入价都不能得到更好的利润，其他更高的买入价更不可能。

例如 prices = [7, 1, 5, 3, 6, 4]：

- 看到 7：min_price = 7，max_profit = 0
- 看到 1：1 更低，min_price = 1
- 看到 5：如果 1 买入、5 卖出，profit = 4，max_profit = 4
- 看到 3：profit = 2，不更新
- 看到 6：profit = 5，max_profit = 5
- 看到 4：profit = 3，不更新

最后返回 5。

这题判题只检查返回的最大利润整数，不要求返回具体哪一天买入或卖出。


常见错误
--------
1. 用双层循环枚举所有买卖日，逻辑能对，但会超时。
2. 忘记卖出日必须在买入日之后，不能拿后面的低价去和前面的高价反着算。
3. 价格一直下降时返回负数；题目要求赚不到钱就返回 0。
4. 用列表保存所有 profit，再求最大值；没有必要，而且可能占用很多空间。
5. 写成 profit.add(...)。Python 列表没有 add 方法，列表追加元素是 append。


Final Python Solution
---------------------
"""


class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            profit = price - min_price
            max_profit = max(max_profit, profit)
            min_price = min(min_price, price)

        return max_profit

