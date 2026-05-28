# Leetcode

这个仓库是我的 LeetCode 学习题库，用来保存已经整理过的题解笔记、易错点、关键词和 Python 解法。

## 内容

- `难度XX-题目名.py`：每道题的学习笔记和 Python 解法，文件名前面的数字是按初学者视角估计的难度。
- `KeyWord.txt`：刷题时积累的英文关键词和中文解释。
- `leetcode-study-flow/`：Codex 刷题工作流，包括解释题目、先讲思路、通过后归档、维护关键词等规则。
- `leetcode-study-flow/agents/openai.yaml`：配套 agent 入口说明。
- `scripts/install-study-flow.ps1`：换电脑后把刷题工作流安装回 Codex 本地 skills 目录的脚本。

## 换电脑恢复

在新电脑上克隆仓库：

```powershell
git clone https://github.com/550355225/Leetcode.git
cd Leetcode
```

安装 Codex 刷题工作流：

```powershell
.\scripts\install-study-flow.ps1
```

之后在这个仓库里打开 Codex，继续按之前的方式说：

```text
Use $leetcode-study-flow ...
```

或者直接发 LeetCode 题目截图/题干，让 Codex 按这个仓库里的 `leetcode-study-flow` 规则解释、判断思路、给代码和归档。

## 已整理题目

- 判断子序列
- 验证回文串
- 移除元素
- 最后一个单词的长度
- 两数之和 II 输入有序数组
- 删除有序数组中的重复项
- Z 字形变换
- 多数元素
- 合并两个有序数组
- 买卖股票的最佳时机
- 买卖股票的最佳时机 II
- 整数转罗马数字
- H 指数
- 除自身以外数组的乘积
- 删除有序数组中的重复项 II
- 盛最多水的容器
- 跳跃游戏
- 旋转数组
- 插入删除和随机获取 O(1)
- 跳跃游戏 II
- 分发糖果
- 文本左右对齐
- 接雨水

## 不上传的本地文件

- `.vscode/`：本机 VS Code 和 Python 解释器路径配置。
- `__pycache__/`：Python 自动生成的缓存。
