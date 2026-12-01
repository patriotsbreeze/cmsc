# CMSC 14100 CBA3 Judge

A LeetCode-style practice page for the CMSC 14100 CBA3 (classes/objects and recursion). It has 29 problems, a Python editor that runs in the browser, and Run/Submit buttons that show each test case's expected and actual values.

**Live site:** https://patriotsbreeze.github.io/cmsc/

- Python runs in your browser through [Brython](https://brython.info/). Nothing is sent to a server.
- Recursion problems reject `for`/`while` loops and comprehensions, and need a function that calls itself.
- Your code and solved problems are saved in your browser's local storage.

## Rebuilding

The problems live in `src/problems.py`. `src/build.py` checks every reference solution with CPython, then builds the page:

```bash
python3 src/build.py
cp src/preview.html index.html
```
