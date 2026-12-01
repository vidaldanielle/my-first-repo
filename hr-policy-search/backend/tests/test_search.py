from search import search_policies
import pytest

SAMPLE_POLICIES = [
    {"id": 1, "title": "Annual Leave Policy", "category": "Leave"},
    {"id": 2, "title": "Sick Leave Policy", "category": "Leave"},
    {"id": 3, "title": "Remote Work Policy", "category": "Workplace"},
    {"id": 4, "title": "Code of Conduct", "category": "Ethics"},
]   
"""
@pytest.fixture
def sample_policies():
    return [
        {"id": 1, "title": "Annual Leave Policy", "category": "Leave"},
        # ...ang iba pa
    ]
    
def test_unknown_keyword(sample_policies):
    assert search_policies(sample_policies, "xyz") == []
"""
def test_matches_title_only():
    result = search_policies(SAMPLE_POLICIES, "remote")

    titles = [policy["title"] for policy in result]
    assert titles == ["Remote Work Policy"]


def test_matches_category():
    result = search_policies(SAMPLE_POLICIES, "ethics")

    titles = [policy["title"] for policy in result]
    assert titles == ["Code of Conduct"]


def test_ignores_uppercase_and_lowercase():
    result = search_policies(SAMPLE_POLICIES, "REMOTE")

    assert len(result) == 1


def test_ignores_spaces_around_keyword():
    result = search_policies(SAMPLE_POLICIES, "  remote  ")

    assert len(result) == 1


def test_spaces_only_returns_all_policies():
    result = search_policies(SAMPLE_POLICIES, "   ")

    assert result == SAMPLE_POLICIES

@pytest.mark.parametrize("keyword", ["leave", "LEAVE", "  Leave  "])
def test_leave_in_any_form_returns_two_policies(keyword):
    result = search_policies(SAMPLE_POLICIES, keyword)

    assert len(result) == 2

def test_unknown_keyword_returns_empty_list():
    result = search_policies(SAMPLE_POLICIES, "xyz")

    assert result == []


def test_empty_keyword_returns_all_policies():
    result = search_policies(SAMPLE_POLICIES, "")

    assert result == SAMPLE_POLICIES

def test_none_keyword_returns_all_policies():
    result = search_policies(SAMPLE_POLICIES, None)

    assert result == SAMPLE_POLICIES