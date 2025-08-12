import sys


def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        cx, cy = map(float, f.readline().split())
        rx, ry = map(float, f.readline().split())
    rx2 = rx * rx
    ry2 = ry * ry

    with open(sys.argv[2], 'r', encoding='utf-8') as f:
        for i in f:
            if not i.strip():
                continue
            x, y = map(float, i.split())
            t = ((x - cx) ** 2) / rx2 + ((y - cy) ** 2) / ry2

            if t == 1:
                print(0)
            elif t < 1:
                print(1)
            else:
                print(2)


main()