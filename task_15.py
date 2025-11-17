def ten_to_bin(x) -> str:
    '''
    :param x: number in decimal number system
    :return: x number in binary number system
    '''
    if x < 2:
        return str(x)
    return ten_to_bin(x // 2) + str(x % 2)


def main():
    x = int(input())
    print(ten_to_bin(x))


if __name__ == '__main__':
    main()
