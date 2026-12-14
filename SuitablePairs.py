
import sys
from bisect import bisect_right
from collections import defaultdict

def suitablePairs():
    input = sys.stdin.readline
    t = int(input())

    for _ in range(t):
        n = int(input())
        a = list(map(int, input().split()))

        pos = defaultdict(list)

        for i, x in enumerate(a):
            pos[x].append(i)

        seen = set()
        r = 1
        ans = 0

        for i in range(n):

            if r < i + 1:
                r = i + 1

            while r < n and a[r] not in seen:
                seen.add(a[r])
                r += 1

            p = pos[a[i]]
            ans += bisect_right(p, r) - bisect_right(p, i)

            if i + 1 < r:
                seen.remove(a[i + 1])

        print(ans)


if __name__ == '__main__':
    suitablePairs()
