"""
49. Group Anagrams

Original Problem
----------------
Given an array of strings strs, group the anagrams together. You can return the
answer in any order.

Example 1:
Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Example 2:
Input: strs = [""]
Output: [[""]]

Example 3:
Input: strs = ["a"]
Output: [["a"]]

Constraints:
- 1 <= strs.length <= 10^4
- 0 <= strs[i].length <= 100
- strs[i] consists of lowercase English letters.


难度
----
4/10

这题是在 242. Valid Anagram 的基础上继续扩展：不是判断两个字符串是不是
字母异位词，而是把一整个字符串数组按照字母异位词关系分组。


中文关键词
----------
group anagrams:
字母异位词分组；把互为字母异位词的字符串放到同一个列表里。

group together:
分到一起；题目里表示相同类型的字符串要放进同一个小组。

any order:
任意顺序；这题里返回的分组顺序、组内字符串顺序都可以不同。

array of strings:
字符串数组；数组里的每个元素都是一个字符串。

signature:
特征标识；用来代表一组字母异位词的共同 key，例如排序后的字符串或字符计数元组。

defaultdict:
Python collections 里的字典变体，访问不存在的 key 时可以自动创建默认值。

tuple:
元组；不可变序列，可以作为字典 key。


本题推荐代码用法
----------------
这题推荐使用 defaultdict(list) 来收集分组：

from collections import defaultdict
groups = defaultdict(list)

defaultdict(list) 是一个会自动创建空列表的字典。

普通字典如果直接写：

d = {}
d["aet"].append("eat")

会报错，因为 "aet" 这个 key 还不存在。

defaultdict(list) 遇到不存在的 key 时，会自动先创建空列表：

groups["aet"] = []

然后再 append：

groups["aet"].append("eat")

这题还需要给每个字符串做一个 key。最直观的 key 是排序后的字符串：

key = "".join(sorted(word))

sorted(word) 会把字符串拆成字符并排序，返回列表。
"".join(...) 再把字符列表拼回字符串。

例如：
- "eat" -> "aet"
- "tea" -> "aet"
- "ate" -> "aet"

它们排序后的 key 一样，所以放进同一组。


方法一：排序后的字符串作为 key
-------------------------------
遍历 strs 中的每个 word：
1. 把 word 排序，得到 key。
2. 把 word 放进 groups[key] 这个列表。
3. 最后返回 groups 的所有 value。

例如：

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

过程：
- "eat" -> "aet" -> groups["aet"] = ["eat"]
- "tea" -> "aet" -> groups["aet"] = ["eat", "tea"]
- "tan" -> "ant" -> groups["ant"] = ["tan"]
- "ate" -> "aet" -> groups["aet"] = ["eat", "tea", "ate"]
- "nat" -> "ant" -> groups["ant"] = ["tan", "nat"]
- "bat" -> "abt" -> groups["abt"] = ["bat"]

最后把字典中的分组列表取出来。


方法二：字符计数元组作为 key
----------------------------
因为题目限制字符串只包含小写英文字母，也可以用 26 位计数数组作为 key。

count = [0] * 26

但是列表不能作为字典 key，因为 list 可以修改。
所以要转成 tuple：

key = tuple(count)

这个方法时间复杂度更好，但代码比排序方法多一点。


常见错误
--------
1. 直接把原字符串作为 key，这样 "eat" 和 "tea" 会被分到不同组。
2. 忘记 sorted(word) 返回的是列表，不是字符串。
3. 忘记用 join 把排序后的字符列表拼成字符串。
4. 用普通字典时，没有先判断 key 是否存在就直接 append。
5. 使用计数数组做 key 时，忘记把 list 转成 tuple。
6. 误以为输出顺序必须和示例一模一样；题目说 any order，所以顺序不重要。


复杂度
------
排序 key 方法：
设 n 是字符串数量，k 是单个字符串最大长度。
时间复杂度：O(n * k log k)
空间复杂度：O(n * k)

计数 key 方法：
时间复杂度：O(n * k)
空间复杂度：O(n * k)


最终代码
--------
"""


class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        from collections import defaultdict

        groups = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            groups[key].append(word)

        return list(groups.values())
