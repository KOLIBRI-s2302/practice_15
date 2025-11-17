def fib(k) -> int:
    '''
    :param k: k-numbered member
    :return: value of k-numbered member of Fibbanachi
    '''
    if k == 1 or k == 2:
        return 1
    else:
        return fib(k - 1) + fib(k - 2)


def main():
    k = int(input())
    print(fib(k))


if __name__ == '__main__':
    main()
