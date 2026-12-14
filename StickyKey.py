
import sys

def stickykey():
    t = int(input())

    for _ in range(t):
        n = int(input())
        s = input().strip()

        cnt = 0

        for i in range(len(s) - 1):
            if s[i] == s[i + 1] and (i == 0 or s[i] != s[i - 1]):
                cnt += 1

        print(cnt)

if __name__ == '__main__':
    stickykey()



# def stickykey():
#     t = int(input())

#     for _ in range(t):
#         n = int(input())
#         s = input()

#         cnt = 0
#         i = 0

#         while i < n - 1:
#             if s[i] == s[i+1]:
#                 cnt += 1

#                 while i < n - 1 and s[i] == s[i+1]:
#                     i += 1
#             else:
#                 i += 1

#         print(cnt)


# if __name__ == '__main__':
#     stickykey()


        # while i < n - 1:
        #     if s[i] == s[i+1]:
        #         cnt += 1
        #         while i < n - 1 and s[i] == s[i+1]:
        #             i += 1
        #     else:
        #         i += 1
#   