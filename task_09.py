def combin(n, k) -> int:
    '''
    :param n: number of places
    :param k: number of choices
    :return: number of combinations
    '''
    if k == 0 or k == n:
        return 1
    if k > n:
        return 0
    else:
        return combin(n - 1, k - 1) + combin(n - 1, k)


def main():
    n = int(input())
    k = int(input())
    print(combin(n, k))


if __name__ == '__main__':
    main()
