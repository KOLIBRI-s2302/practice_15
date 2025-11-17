def sum_progress(a1, r, n) -> int:
    '''
    :param a1: first member of progression
    :param r: difference of progression
    :param n: number of members
    :return: sum up to n-numbered member of progression
    '''
    if n == 0:
        return 0
    else:
        return a1 + sum_progress(a1 + r, r, n - 1)


def main():
    a1 = int(input())
    r = int(input())
    n = int(input())
    print(sum_progress(a1, r, n))


if __name__ == '__main__':
    main()
