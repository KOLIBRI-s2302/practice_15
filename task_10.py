def maxlist(a) -> int or None:
    '''
    :param a: list of number
    :return: max number in the list
    '''
    if not a:
        return None
    if len(a) == 1:
        return a[0]
    else:
        rest_max = maxlist(a[1:])
        return a[0] if a[0] > rest_max else rest_max


def main():
    a = input().split(' ')
    print(maxlist(a))


if __name__ == '__main__':
    main()
   