def search(a,x) -> int or None:
    '''
    :param a: list of number
    :param x: searched number
    :return: 1 or 0: 1 for 'yes' and 0 for 'no' or None if no list
    '''
    if not a:
        return 0
    if int(a[0]) == x:
        return 1
    if a:
        return search(a[1:],x)


def main():
    a = input().split(' ')
    x = int(input())
    print(search(a, x))


if __name__ == '__main__':
    main()
