def pownum(a, n) -> int:
    '''
    :param a: initial number
    :param n: degree of initial number
    :return: value of initial number in certain degree
    '''
    if n == 0:
        return 1
    if n == 1:
        return a ** n
    else:
        return pownum(a, n - 1) * a


def main() -> None:
    a = int(input())
    n = int(input())
    print(pownum(a, n))


if __name__ == '__main__':
    main()
