def odd_list(a,n) -> int or None:
    '''
    :param a: list of number
    :param n: number of elements in list
    :return: list of odd numbers
    '''
    if n == 0:
        return []
    current = int(a[0])
    rest_odds = odd_list(a[1:], n - 1)
    if current % 2 == 0:
        return [current] + rest_odds
    else:
        return rest_odds


def main():
    a = input().split(' ')
    n = len(a)
    print(odd_list(a, n))

if __name__ == '__main__':
    main()
