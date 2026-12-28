"""Re-use the cycle 111 inputs and contrast on disjoint events in the same participants."""
from concurrent.futures import ThreadPoolExecutor
from transition import emit, pair


def repeat(i):
    first = pair(i)
    if first is not None:
        return pair(i, reverse=True, exclude=first[2])


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        emit(list(pool.map(repeat, [i for i in range(1,24) if i!=21])), 'transition_repeat.tsv')
