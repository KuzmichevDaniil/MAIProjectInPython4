from .errors import IncorrectTypePassed


def insertion(lst: list) -> list:
    """Возвращает новый список, отсортированный вставками по возрастанию"""
    if not isinstance(lst, list):
        raise IncorrectTypePassed(lst)

    res = lst.copy()

    for i in range(1, len(res)):
        curr = res[i]
        j = i
        while j > 0 and curr < res[j - 1]:
            res[j] = res[j - 1]
            j -= 1

        res[j] = curr

    return res


def quick(lst: list) -> list:
    """Возвращает новый список, упорядоченный по возрастанию быстрой сортировкой (разделяй и влавствуй)"""
    if not isinstance(lst, list):
        raise IncorrectTypePassed(lst)

    if len(lst) <= 1:
        return lst.copy()

    pvt = lst[len(lst) // 2]

    left = [x for x in lst if x < pvt]
    curr = [x for x in lst if x == pvt]
    right = [x for x in lst if x > pvt]

    return quick(left) + curr + quick(right)
