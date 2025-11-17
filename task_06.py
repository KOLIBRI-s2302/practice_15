def degree5(n) -> int:
    '''
    :param n: initial number for checking
    :return: degree of number 5
    '''
    if n == 1:
        return 0
    elif n % 5 == 0:
        result = degree5(n // 5)
        if result != -1:
            return result + 1
        else:
            return -1
    else:
        return -1


def main():
    n = int(input())
    print(degree5(n))


if __name__ == '__main__':
    main()
