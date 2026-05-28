---
name: leetcode-study-flow
description: Explain and archive LeetCode problems for the user's LEET folder learning workflow. Use when the user asks about a coding problem in or for a leet/LEET folder, asks to explain a LeetCode problem, asks to save an accepted problem solution, or wants keyword vocabulary collected while studying algorithm questions.
---

# LeetCode Study Flow

Follow this workflow for LeetCode-style questions in a `leet` or `LEET` folder.

## Explain a Problem

1. Identify the problem title and original English statement from the user, screenshots, local files, or context.
2. Before explaining the algorithm, extract likely difficult words from the original statement:
   - uncommon words
   - long words
   - professional or algorithmic terms
   - words the user explicitly asks about
3. Explain those words in Chinese first, using short and concrete definitions.
4. Maintain `KeyWord.txt` in the active LEET folder:
   - create it if missing
   - append only keywords that are not already present
   - include both inferred difficult words and words the user explicitly asks to explain
5. If the user provides their own solution idea, analyze that idea first:
   - say which parts are correct
   - point out missing cases or risky details
   - judge whether the idea is an optimal or best-answer approach for LeetCode
   - if it is not optimal, explain why with time/space complexity and give the optimal idea before code
   - do not give final solution code yet
6. If the user does not provide a solution idea, assume they may not have a clear approach or may not fully understand the statement:
   - explain the problem and a possible solving logic in Chinese
   - do not give final solution code yet
7. Give the final answer/code only after the user explicitly confirms, asks for the answer, asks for code, or says they are ready.
8. When summarizing the logic, write enough detail for later review:
   - do not reduce the idea to a single short sentence
   - explain the role of key variables or pointers
   - mention what the judge actually checks
   - include a small example when it helps memory
   - keep it beginner-friendly and concrete
9. If multiple solution methods are discovered while explaining a problem, preserve all useful methods in the archived problem note:
   - separate each method with its own heading
   - explain each method's intuition, steps, and complexity
   - clearly mark which method is easiest to understand and which is optimal when they differ
10. Do not create standalone Markdown notes for one problem unless the user explicitly asks for a `.md` file. For ordinary accepted-problem archiving, use the Python study-note file format described below.

## Save an Accepted Problem

When the user says the problem can pass, asks to save it, or asks to archive it:

1. Create a Python file in the active LEET folder.
2. Judge the problem difficulty from 1 to 10 for a beginner:
   - 1 means very basic, an entry-level learner can usually solve it after understanding the statement
   - 10 means it requires several practiced techniques or substantial algorithm maturity
3. Put the difficulty at the start of the filename using two digits, for example `难度04-合并两个有序数组.py`.
4. Use the Chinese problem title after the difficulty prefix when known.
5. Include, in this order:
   - English original problem statement
   - difficulty rating
   - Chinese keyword notes
   - Chinese reasoning and full logic; include all useful solution methods if multiple were discussed
   - common mistakes, usually 1-5 items; use fewer for easy problems and more for complex problems
   - final Python solution
6. Keep the file useful as a study note, not just runnable code.

## Style

- Explain gently and concretely for a learner.
- Prefer examples with pointer positions and array states.
- Distinguish clearly between problem guarantees, inputs, valid elements, placeholder space, and implementation steps.
- For constraints, explain that they are input guarantees unless the problem requires validation.
- Default to teaching the reasoning first and withhold final code until the user asks for it.
- Make saved summaries useful for future review, with enough context that a beginner can reconstruct the idea later.
- Include likely beginner mistakes in saved notes, especially pointer starting values, pointer update location, boundary cases, and what the judge actually checks.
- When a problem has multiple meaningful approaches, archive the approaches together instead of only saving the final best one.
