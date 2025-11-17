def ten_to_n(x, n) -> str:
    '''
    :param x: n-number system
    :param x: number in decimal number system
    :return: x number in n-number system
    '''
    if x < n:
        if x < 10:
            return str(x)
        else:
            return chr(ord('A') + x - 10)
    else:
        remainder = x % n
        if remainder < 10:
            digit = str(remainder)
        else:
            digit = chr(ord('A') + remainder - 10)
        return ten_to_n(x // n, n) + digit


def main():
    x = int(input())
    n = int(input())
    print(ten_to_n(x, n))


if __name__ == '__main__':
    main()
