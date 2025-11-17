def nod(a, b) -> int:
    '''
    :param a: first number
    :param b: second number
    :return: Max divider for those numbers
    '''
    if b == 0:
        return a
    else:
        return nod(b, a % b)


def main():
    a = int(input())
    b = int(input())
    print(nod(a, b))


if __name__ == '__main__':
    main()
