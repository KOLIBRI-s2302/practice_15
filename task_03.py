def progress(a1, r, n) -> int:
    '''
    :param a1: first member of progression
    :param r: difference of progression
    :param n: number of members
    :return: n-numbered member of progression
    '''
    if n == 1:
        return a1
    else:
        return progress(a1, r, n - 1) + r


def main():
    a1 = int(input())
    r = int(input())
    n = int(input())
    print(progress(a1, r, n))


if __name__ == '__main__':
    main()
