import random
from unittest.mock import patch

import pytest
from hypothesis import given, settings, strategies as st
import original
import optimized


def measure(impl, n, seed):
    random.seed(seed)
    answer = impl.run_task(n)
    return answer, random.getstate()


@pytest.mark.parametrize('n', [-4, 0, 1, 2, 3, 4, 5, 6, 7, 50, 5000])
@pytest.mark.parametrize('seed', [0, 42, 875])
def test_same_value_and_rng(n, seed):
    assert measure(original, n, seed) == measure(optimized, n, seed)


@pytest.mark.parametrize('impl', [original, optimized])
@pytest.mark.parametrize('n', [0, 1, 3, 4, 17])
def test_exact_count(impl, n):
    with patch('random.random', return_value=0.25) as rng:
        count = (n + 2) // 3
        assert impl.build_and_copy(n) == (count, count * 12.5)
        assert rng.call_count == n * 50


@settings(max_examples=100, derandomize=True, deadline=None)
@given(st.integers(-4, 250), st.integers(0, 2**32-1))
def test_random(n, seed):
    assert measure(original, n, seed) == measure(optimized, n, seed)

