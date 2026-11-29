import unittest
from grades import clean_grades, average, mention


class TestCleanGrades:
    def test_keeps_valid_numbers(self):
        assert clean_grades([10, 15, 8]) == [10, 15, 8]

    def test_removes_out_of_range(self):
        assert clean_grades([-1, 25, 10]) == [10]

    def test_removes_non_numeric(self):
        assert clean_grades([10, "abc", None, 12]) == [10, 12]

    def test_empty_list(self):
        assert clean_grades([]) == []


class TestAverage:
    def test_average_normal(self):
        assert average([10, 20]) == 15

    def test_average_empty_returns_none(self):
        assert average([]) is None

    def test_average_single(self):
        assert average([12]) == 12


class TestMention:
    def test_none(self):
        assert mention(None) == "Aucune note"

    def test_insuffisant(self):
        assert mention(9.9) == "Insuffisant"

    def test_moyen(self):
        assert mention(10) == "Moyen"
        assert mention(13.9) == "Moyen"

    def test_bien(self):
        assert mention(14) == "Bien"
        assert mention(18) == "Bien"
