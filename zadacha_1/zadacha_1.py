import sys


def solution(n, m):
    path = []
    start = 1
    while True:
        path.append(start)
        end = ((start - 1) + (m - 1)) % n + 1
        if end == 1:
            break
        start = end
    return path


def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        n1, m1, n2, m2 = map(int, f.read().split())
        first_path = solution(n1, m1)
        second_path = solution(n2, m2)
        total = first_path + second_path

        print(*total)


main()
