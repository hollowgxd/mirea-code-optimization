import random
from itertools import product

import pytest
from hypothesis import given, settings, strategies as st
import original
import optimized


@pytest.mark.parametrize('impl', [original, optimized])
@pytest.mark.parametrize('a, b, k, expected', [
    ('', 'x', 0, 0), ('abc', '', 0, 1), ('abc', 'abc', 3, 1),
    ('aaaa', 'aaa', 1, 3), ('абаба', 'баба', 3, 3), ('a', 'b', 1, 0),
    ('abc', 'bac', 2, 0), ('xy', 'xy', 3, 0), ('😀a', '😀a', 1, 3)])
def test_examples(impl, a, b, k, expected):
    assert impl.count_substrings(a, b, k) == expected


@pytest.mark.parametrize('impl', [original, optimized])
def test_order(impl):
    assert impl.unique_intersection([3, 2, 3, -1, 4], [-1, 3, 2, 2]) == [3, 2, -1]
    assert impl.unique_intersection([], [1]) == []


@settings(max_examples=240, derandomize=True, deadline=None)
@given(st.text(alphabet='abcё🐈', max_size=15),
       st.text(alphabet='abcё🐈', max_size=15), st.integers(-2, 12))
def test_texts(a, b, k):
    assert optimized.count_substrings(a, b, k) == original.count_substrings(a, b, k)


@settings(max_examples=160, derandomize=True)
@given(st.lists(st.integers(-8, 8), max_size=50),
       st.lists(st.integers(-8, 8), max_size=50))
def test_lists(a, b):
    assert optimized.unique_intersection(a, b) == original.unique_intersection(a, b)


def test_exhaustive_binary_strings():
    strings = [''.join(p) for n in range(6) for p in product('ab', repeat=n)]
    for a, b, k in product(strings, strings, range(0, 7)):
        assert original.count_substrings(a, b, k) == optimized.count_substrings(a, b, k)


@pytest.mark.parametrize('n', [0, 1, 7, 42, 100])
def test_run(n):
    random.seed(42)
    expected = original.run_task(n)
    random.seed(42)
    assert optimized.run_task(n) == expected

