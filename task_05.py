def mod_number(a, b) -> int:
    '''
    :param a: dividing number
    :param b: divider number
    :return: remainder of division
    '''
    if a < b:
        return a % b
    else:
        return mod_number(a - b, b)


def main():
    a = int(input())
    b = int(input())
    print(mod_number(a, b))


if __name__ == '__main__':
    main()
