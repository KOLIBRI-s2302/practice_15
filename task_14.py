def numbers(x) -> int or None:
    '''
    :param x: initial number
    :return: strokes, which contain its digits in reverse order
    '''
    if x == '':
        return None
    if x < 10:
        print(x % 10)
    else:
        print(x % 10)
        return numbers(x // 10)


def main():
    x = int(input())
    numbers(x)


if __name__ == '__main__':
    main()
