import pytest
from simple_math import SimpleMath

@pytest.fixture
def sm():
    return SimpleMath()

# ---- square ----
@pytest.mark.positive_test
@pytest.mark.parametrize("x, expected", [(2, 4), (0, 0), (-3, 9), (5.5, 30.25)])
def test_square(sm, x, expected):
    assert sm.square(x) == expected

# ---- cube ----
@pytest.mark.positive_test
@pytest.mark.parametrize("x, expected", [(3, 27), (0, 0), (-3, -27), (1.5, 3.375)])
def test_cube(sm, x, expected):
    assert sm.cube(x) == expected

# Негативные кейсы: типы, которые не поддержаны
@pytest.mark.negative_test
@pytest.mark.parametrize("bad", ["a", None, [1]])
def test_square_type_errors(sm, bad):
    with pytest.raises(TypeError):
        sm.square(bad)

@pytest.mark.negative_test
@pytest.mark.parametrize("bad", ["a", None, [1]])
def test_cube_type_errors(sm, bad):
    with pytest.raises(TypeError):
        sm.cube(bad)

import sys
import pytest

# --- demo: skip / skipif / xfail ---
@pytest.mark.skip(reason="demo skip from lesson")
def test_demo_skip():
    assert True

@pytest.mark.skipif(sys.version_info < (3, 11), reason="needs Python 3.11+")
def test_demo_skipif():
    assert True

@pytest.mark.xfail(strict=True, reason="expected fail demo")
def test_demo_xfail():
    assert 1 + 1 == 3
