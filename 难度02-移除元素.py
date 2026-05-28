"""
27. Remove Element

Original Problem
----------------
Given an integer array nums and an integer val, remove all occurrences of val
in nums in-place. The order of the elements may be changed. Then return the
number of elements in nums which are not equal to val.

Consider the number of elements in nums which are not equal to val be k, to
get accepted, you need to do the following things:

- Change the array nums such that the first k elements of nums contain the
  elements which are not equal to val. The remaining elements of nums are not
  important as well as the size of nums.
- Return k.

Custom Judge:
The judge will test your solution with the following code:

int[] nums = [...]; // Input array
int val = ...; // Value to remove
int[] expectedNums = [...]; // The expected answer with correct length.
                            // It is sorted with no values equaling val.

int k = removeElement(nums, val); // Calls your implementation

assert k == expectedNums.length;
sort(nums, 0, k); // Sort the first k elements of nums
for (int i = 0; i < actualLength; i++) {
    assert nums[i] == expectedNums[i];
}

If all assertions pass, then your solution will be accepted.

Example 1:
Input: nums = [3,2,2,3], val = 3
Output: 2, nums = [2,2,_,_]
Explanation: Your function should return k = 2, with the first two elements of
nums being 2. It does not matter what you leave beyond the returned k.

Example 2:
Input: nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5, nums = [0,1,4,0,3,_,_,_]
Explanation: Your function should return k = 5, with the first five elements of
nums containing 0, 0, 1, 3, and 4. Note that the five elements can be returned
in any order. It does not matter what you leave beyond the returned k.

Constraints:
- 0 <= nums.length <= 100
- 0 <= nums[i] <= 50
- 0 <= val <= 100


难度
----
2/10

这题是入门级原地数组题。
难点不在代码本身，而在理解 LeetCode 只检查 nums 前 k 个元素，k 后面的残留内容不重要。


中文关键词
----------
occurrences:
出现次数；所有出现的地方。题目里表示 nums 中所有等于 val 的元素。

in-place:
原地修改。这里要求直接修改传入的 nums，而不是创建一个新数组作为答案返回。

not equal to:
不等于。题目中表示需要保留下来的元素都不是 val。

remaining:
剩余的。题目里说返回 k 之后，nums 后面剩余的元素不重要。

not important:
不重要。题目里表示 nums[k] 后面的内容不会被检查。

custom judge:
自定义判题器。题目用自己的检查代码来验证你的返回值和数组前 k 位。

assertions:
断言检查。判题器用它来确认你的结果是否正确。

any order:
任意顺序。题目里表示保留下来的元素顺序可以改变。


中文逻辑
--------
这道题给了一个数组 nums 和一个整数 val。
题目要求我们从 nums 中移除所有等于 val 的元素，然后返回一个数字 k。
这个 k 表示：删除 val 之后，nums 中还应该保留多少个元素。

但是这里的“移除”不一定是真的把数组长度变短。
题目明确说：返回 k 之后，nums 中超过前 k 个位置的元素不重要。
也就是说，LeetCode 只会检查 nums 的前 k 个元素是否都是应该保留的元素，不会检查 k 后面的残留内容。

所以我们的目标不是把整个 nums 清理得完全干净，而是把所有不等于 val 的元素移动到数组前面。
至于后面的元素是什么，可以不用管。

我们设置一个变量 k = 0。
k 的含义是：下一个保留元素应该放到 nums 的哪个位置。
也可以把 nums[0] 到 nums[k - 1] 理解成“已经整理好的保留区”。

然后从左到右遍历 nums 中的每个元素。

如果当前元素等于 val，说明它是要被移除的元素。
这时我们直接跳过它，不做任何操作，k 也不变。

如果当前元素不等于 val，说明它是应该保留的元素。
我们就把这个元素写到 nums[k]，然后让 k += 1。
这样下一次遇到保留元素时，就会放到下一个位置。

遍历结束后，nums[0] 到 nums[k - 1] 这一段就都是不等于 val 的元素。
这些就是题目真正会检查的有效内容。
nums[k] 后面的内容可能是旧值、重复值，甚至可能还有 val，但题目不会检查，所以不影响答案。

举例：
nums = [0, 1, 2, 2, 3, 0, 4, 2], val = 2

开始 k = 0。
看到 0，不等于 2，把 0 放到 nums[0]，k 变成 1。
看到 1，不等于 2，把 1 放到 nums[1]，k 变成 2。
看到 2，等于 val，跳过，k 不变。
再看到 2，继续跳过。
看到 3，不等于 2，把 3 放到 nums[2]，k 变成 3。
看到 0，不等于 2，把 0 放到 nums[3]，k 变成 4。
看到 4，不等于 2，把 4 放到 nums[4]，k 变成 5。
最后看到 2，跳过。

最后 k = 5，nums 前 5 个元素就是应该保留的内容。
后面的元素不管是什么都不会被检查。

这题的核心是：不要真的删除元素，而是用 k 维护数组前面的保留区。
遍历 nums 时，遇到不等于 val 的元素就放进保留区；遇到等于 val 的元素就跳过。
最后返回保留区长度 k。


易错点
------
1. 真的用 remove 或 pop 一边遍历一边删除。
   删除会导致后面的元素左移，指针容易跳过元素。

2. 误以为必须清理 nums 的全部内容。
   题目只检查 nums 前 k 个元素，k 后面的内容不重要。

3. 把 k 写成遍历下标。
   k 表示保留区长度，也表示下一个保留元素要写入的位置，不是当前遍历位置。

4. 遇到 val 时也让 k += 1。
   只有遇到不等于 val 的保留元素时，保留区才变长。


题解代码
--------
"""


class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        k = 0

        for num in nums:
            if num != val:
                nums[k] = num
                k += 1

        return k


if __name__ == "__main__":
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    k = Solution().removeElement(nums, 2)
    print(k, nums[:k])
