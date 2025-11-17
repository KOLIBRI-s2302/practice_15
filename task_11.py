def ind_maxlist(a) -> int or None:
    '''
    :param a: list of number
    :return: index of max number in the list
    '''
    if not a:
        return None
    if len(a) == 1:
        return 0
    else:
        rest_max = ind_maxlist(a[1:])
        if a[0] > a[rest_max + 1]:
            return 0
        else:
            return rest_max + 1


def main():
    a = input().split(' ')
    print(ind_maxlist(a))


if __name__ == '__main__':
    main()
