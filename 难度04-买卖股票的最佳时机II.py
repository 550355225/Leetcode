"""
122. Best Time to Buy and Sell Stock II

Original Problem
----------------
You are given an integer array prices where prices[i] is the price of a given
stock on the i-th day.

On each day, you may decide to buy and/or sell the stock. You can only hold at
most one share of the stock at any time. However, you can sell and buy the
stock multiple times on the same day, ensuring you never hold more than one
share of the stock.

Find and return the maximum profit you can achieve.

Example 1:
Input: prices = [7,1,5,3,6,4]
Output: 7
Explanation: Buy on day 2 (price = 1) and sell on day 3 (price = 5),
profit = 5 - 1 = 4.
Then buy on day 4 (price = 3) and sell on day 5 (price = 6),
profit = 6 - 3 = 3.
Total profit is 4 + 3 = 7.

Example 2:
Input: prices = [1,2,3,4,5]
Output: 4
Explanation: Buy on day 1 (price = 1) and sell on day 5 (price = 5),
profit = 5 - 1 = 4.
Total profit is 4.

Example 3:
Input: prices = [7,6,4,3,1]
Output: 0
Explanation: There is no way to make a positive profit, so we never buy the
stock to achieve the maximum profit of 0.

Constraints:
- 1 <= prices.length <= 3 * 10^4
- 0 <= prices[i] <= 10^4


难度
----
4/10

这题和 121. Best Time to Buy and Sell Stock 很像，但交易规则不同。
121 只能买卖一次；122 可以买卖多次。
所以这题不需要找“全局最低买入价 + 最大单次利润”，而是要把每一段能赚的钱都加起来。


中文关键词
----------
at most:
最多；题目里 at most one share 表示任意时刻最多只能持有一股。

share:
股；一份股票，这题里表示你手上最多只能拿一股股票。

multiple times:
多次；这题允许买卖不止一次，只要遵守不能同时持有多股。

same day:
同一天；题目允许同一天卖出后再买入，但不能同时持有超过一股。

positive profit:
正利润；大于 0 的利润，表示这段买卖是赚钱的。

profit:
利润；卖出价格减去买入价格后赚到的钱。


中文逻辑
--------
题目给我们一个数组 prices，prices[i] 表示第 i 天股票的价格。
这次可以做多次交易，也就是可以买、卖、再买、再卖。
但是任意时刻最多只能持有一股股票，所以不能连续买入多股后再一起卖出。

这题最重要的规律是：
只要明天比今天贵，就可以今天买、明天卖，把这段上涨利润拿到。

例如 prices = [7, 1, 5, 3, 6, 4]：

- 7 到 1：下降，不赚钱，不加。
- 1 到 5：上涨，赚 5 - 1 = 4。
- 5 到 3：下降，不赚钱，不加。
- 3 到 6：上涨，赚 6 - 3 = 3。
- 6 到 4：下降，不赚钱，不加。

最后总利润是 4 + 3 = 7。

为什么这样可以？

因为一段连续上涨可以拆开算，利润不变。
例如 prices = [1, 2, 3, 4, 5]：

如果第 1 天买入、第 5 天卖出，利润是：
5 - 1 = 4

如果每天上涨都做一次小交易，利润是：
(2 - 1) + (3 - 2) + (4 - 3) + (5 - 4)
= 1 + 1 + 1 + 1
= 4

结果一样。
所以我们不需要真的记录哪天买、哪天卖，只要把所有相邻上涨的差值加起来。

这题可以理解成一种贪心：
看到能赚的相邻差价就拿下。
由于题目允许多次交易，这些小利润加起来就是最大利润。

和 121 的区别：

- 121 只能交易一次，所以要维护历史最低价和最大单次利润。
- 122 可以交易多次，所以要累加所有相邻上涨利润。

LeetCode 判题只检查返回的最大利润整数，不要求返回具体交易日期。


常见错误
--------
1. 还按 121 的方法只找一次最大利润，会漏掉多次交易的收益。
2. 用双层循环枚举所有买卖组合，思路复杂且没有必要。
3. 忘记只能持有一股，误以为可以连续买入很多次再卖。
4. 把下降的差值也加进去，导致利润变小。
5. 索引从 0 开始比较 prices[i] 和 prices[i - 1]，可能误用最后一个元素；更清楚的写法是从 i = 1 开始。


Final Python Solution
---------------------
"""


class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        max_profit = 0

        for i in range(1, len(prices)):
            profit = prices[i] - prices[i - 1]
            if profit > 0:
                max_profit += profit

        return max_profit

