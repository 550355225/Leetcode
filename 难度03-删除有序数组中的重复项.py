"""
26. Remove Duplicates from Sorted Array

Original Problem
----------------
Given an integer array nums sorted in non-decreasing order, remove the
duplicates in-place such that each unique element appears only once. The
relative order of the elements should be kept the same. Then return the number
of unique elements in nums.

Consider the number of unique elements in nums to be k. After removing
duplicates, return the number of unique elements k.

The first k elements of nums should contain the unique numbers in sorted order.
The remaining elements beyond index k - 1 can be ignored.

Custom Judge:
The judge will test your solution with the following code:

int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}

If all assertions pass, then your solution will be accepted.

Example 1:
Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]
Explanation: Your function should return k = 2, with the first two elements of
nums being 1 and 2 respectively. It does not matter what you leave beyond the
returned k.

Example 2:
Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
Explanation: Your function should return k = 5, with the first five elements of
nums being 0, 1, 2, 3, and 4 respectively. It does not matter what you leave
beyond the returned k.

Constraints:
- 1 <= nums.length <= 3 * 10^4
- -100 <= nums[i] <= 100
- nums is sorted in non-decreasing order.


难度
----
3/10

这题属于简单题，但比“移除元素”多了一层判断：不是删除某个固定 val，而是判断当前数字是否已经在保留区出现过。
因为数组已经有序，重复数字一定挨在一起，所以只需要和上一个已经保留的数字比较。


中文关键词
----------
duplicates:
重复项；重复出现的元素。题目里表示数组中重复的数字。

unique:
唯一的；不重复的。题目里表示每个数字只保留一次。

only once:
只出现一次。题目里表示去重后每个唯一元素只能出现一次。

relative order:
相对顺序。题目里表示保留下来的元素前后顺序要和原数组一致。

the same:
相同的。题目里表示相对顺序不能改变。

beyond index:
超过某个下标之后。题目里 beyond index k - 1 表示 k - 1 后面的内容可以忽略。


中文逻辑
--------
这道题给了一个已经排好序的数组 nums，要求把重复的数字去掉，让每个不同的数字只保留一次。
最后返回 k，k 表示去重后有多少个唯一元素。

这里同样不需要真的缩短 nums 的长度。
LeetCode 只会检查 nums 的前 k 个元素是否是去重后的结果。
nums[k] 后面的内容可以忽略。

因为 nums 已经是非递减顺序，所以相同的数字一定会连在一起。
例如：
[0, 0, 1, 1, 1, 2, 2, 3]

去重后应该保留：
[0, 1, 2, 3]

我们可以把数组前面的一段看成“保留区”。
k 表示当前保留区的长度，也表示下一个唯一元素应该写入的位置。

由于题目保证 nums 至少有一个元素，所以 nums[0] 一定要保留。
第一个元素前面没有任何数字，它不可能是前面某个数字的重复。
所以一开始就可以认为 nums[0] 已经在答案里，令 k = 1。

然后从 nums[1] 开始遍历。
每次看当前元素 nums[i]，把它和 nums[k - 1] 比较。
nums[k - 1] 表示保留区最后一个元素，也就是目前答案里的最后一个唯一值。

如果 nums[i] 和 nums[k - 1] 相同，说明当前数字是重复项，跳过。
如果 nums[i] 和 nums[k - 1] 不同，说明遇到了一个新的唯一值。
这时把 nums[i] 写到 nums[k]，然后 k += 1。

举例：
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]

开始默认保留第一个 0：
k = 1，保留区是 [0]

看到第二个 0，和 nums[k - 1] 相同，跳过。
看到 1，和 nums[k - 1] 不同，把 1 放到 nums[1]，k = 2。
继续看到 1，重复，跳过。
看到 2，和保留区最后一个元素不同，把 2 放到 nums[2]，k = 3。
后面的 3 和 4 也是同样处理。

最后 nums 前 5 个元素就是：
[0, 1, 2, 3, 4]

这题的核心是：利用数组已经有序这一点，只需要判断当前元素是否和上一个已保留元素不同。
不同就放进保留区，相同就跳过。


易错点
------
1. k 从 0 开始，然后直接比较 nums[k - 1]。
   在 Python 中 nums[-1] 会取最后一个元素，逻辑会错；在很多语言里会越界。
   这题 nums 非空，所以可以默认 nums[0] 已经保留，k 从 1 开始。

2. 把 k += 1 放到 if 外面。
   k 只有在发现新的唯一元素，并且真的写入 nums[k] 之后才应该增加。
   如果重复元素也让 k 增加，返回的有效长度就会变大，答案会错。

3. 判断当前元素是否小于下一个元素。
   这种写法需要额外处理最后一个元素，也不如比较“当前元素”和“上一个已保留元素”自然。

4. 忘记题目要求 relative order 保持不变。
   这题不能随便交换元素顺序，保留下来的唯一元素应该保持原数组里的相对顺序。

5. 使用 nums[1:] 虽然能通过，但会创建切片副本。
   更标准的原地写法是用 range(1, len(nums)) 按下标遍历。


题解代码
--------
"""


class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        k = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[k - 1]:
                nums[k] = nums[i]
                k += 1

        return k


if __name__ == "__main__":
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = Solution().removeDuplicates(nums)
    print(k, nums[:k])
