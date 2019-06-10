#two classic dynamic-programming problems:
#  1. fibonacci with memoization (top-down)
#  2. longest common subsequence (bottom-up table)
#shows both styles — recursive-with-cache and iterative-with-2D-array.

from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def lcs(a: str, b: str) -> int:
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


if __name__ == "__main__":
    print("fib(30):", fib(30))
    print('lcs("ABCBDAB", "BDCABA"):', lcs("ABCBDAB", "BDCABA"))
