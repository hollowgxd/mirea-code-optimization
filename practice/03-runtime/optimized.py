"""Вариант 1. Различные общие подстроки и устойчивое пересечение."""
import random
import string
import time


def count_substrings(s1: str, s2: str, min_len: int = 3) -> int:
    # При неположительном пороге исходник учитывает и пустой срез,
    # но только если внешний цикл по s1 выполнен хотя бы один раз.
    empty = int(bool(s1) and min_len <= 0)
    threshold = max(min_len, 1)
    if min(len(s1), len(s2)) < threshold:
        return empty
    # Для каждого состояния храним переходы, суффиксную ссылку и
    # максимальную длину строки. Автомат строится по первой строке.
    edges, link, length = [{}], [-1], [0]
    last = 0
    for ch in s1:
        cur = len(edges)
        edges.append({})
        length.append(length[last] + 1)
        link.append(0)
        p = last
        while p >= 0 and ch not in edges[p]:
            edges[p][ch] = cur
            p = link[p]
        if p >= 0:
            q = edges[p][ch]
            if length[p] + 1 == length[q]:
                link[cur] = q
            else:
                clone = len(edges)
                edges.append(edges[q].copy())
                length.append(length[p] + 1)
                link.append(link[q])
                while p >= 0 and edges[p].get(ch) == q:
                    edges[p][ch] = clone
                    p = link[p]
                link[cur] = link[q] = clone
        last = cur
    # Максимальная совпавшая длина в каждом состоянии.
    best = [0] * len(edges)
    state = size = 0
    for ch in s2:
        while state and ch not in edges[state]:
            state = link[state]
            size = length[state]
        if ch in edges[state]:
            state = edges[state][ch]
            size += 1
            best[state] = max(best[state], size)
        else:
            state = size = 0
    # Корзины по длине не требуют сравнивающей сортировки.
    buckets = [[] for _ in range(len(s1) + 1)]
    for v in range(1, len(edges)):
        buckets[length[v]].append(v)
    total = empty
    for bucket in reversed(buckets):
        for v in bucket:
            parent = link[v]
            best[parent] = max(best[parent], min(length[parent], best[v]))
            lower = max(length[parent] + 1, threshold)
            total += max(0, best[v] - lower + 1)
    return total


def unique_intersection(a: list[int], b: list[int]) -> list[int]:
    remaining = set(b)
    result = []
    for value in a:
        if value in remaining:
            result.append(value)
            remaining.remove(value)
    return result

def generate_data(n: int):
    alphabet = string.ascii_lowercase + string.digits
    s1 = "".join(random.choices(alphabet, k=n))
    s2 = "".join(random.choices(alphabet, k=n))
    a = [random.randint(0, n * 3) for _ in range(n)]
    b = [random.randint(0, n * 3) for _ in range(n)]
    return s1, s2, a, b


def run_task(n: int):
    s1, s2, a, b = generate_data(n)
    cnt = count_substrings(s1, s2, min_len=3)
    inter = unique_intersection(a, b)
    return cnt, len(inter)


if __name__ == "__main__":
    random.seed(42)
    for n in [200, 400, 800]:
        start = time.perf_counter()
        res = run_task(n)
        elapsed = time.perf_counter() - start
        print(f"N={n:4d}  result={res}  time={elapsed:.4f}s")
