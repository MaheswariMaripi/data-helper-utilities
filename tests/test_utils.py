
import pytest

from data_helpers.utils import (
    clean_text,
    calculate_average,
    remove_duplicates
)


# Tests for clean_text()
def test_clean_text():
    assert clean_text("   Hello    World   ") == "Hello World"


def test_clean_text_empty():
    assert clean_text("") == ""


# Tests for calculate_average()
def test_calculate_average():
    assert calculate_average([10, 20, 30, 40]) == 25.0


def test_calculate_average_empty():
    with pytest.raises(ValueError):
        calculate_average([])


# Tests for remove_duplicates()
def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]


def test_remove_duplicates_no_duplicates():
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]
