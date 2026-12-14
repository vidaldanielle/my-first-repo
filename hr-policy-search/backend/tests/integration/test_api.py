import pytest

def test_search_returns_the_known_policy(client, known_policy):
    response = client.get("/policies", params={"q": "zebra"})

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == known_policy["id"]
    assert data[0]["title"] == "Zebra Quarterly Review Policy"
    assert data[0]["category"] == "Testing"
    assert data[0]["effective_date"] == "2024-01-01"


def test_unknown_keyword_returns_empty_list(client, known_policy):
    response = client.get("/policies", params={"q": "xyz"})

    assert response.status_code == 200
    assert response.json() == []


def test_empty_search_returns_all_policies(client, known_policy):
    response = client.get("/policies")

    assert response.status_code == 200
    ids = [policy["id"] for policy in response.json()]
    assert ids == [known_policy["id"]]


def test_search_ignores_uppercase_and_lowercase(client, known_policy):
    response = client.get("/policies", params={"q": "ZEBRA"})

    assert len(response.json()) == 1


def test_search_ignores_spaces_around_keyword(client, known_policy):
    response = client.get("/policies", params={"q": "  zebra  "})

    assert len(response.json()) == 1


def test_search_matches_category(client, known_policy):
    response = client.get("/policies", params={"q": "testing"})

    assert len(response.json()) == 1


def test_category_filter_returns_matching_policy(client, known_policy):
    response = client.get("/policies", params={"category": "testing"})

    assert [policy["id"] for policy in response.json()] == [known_policy["id"]]


def test_category_filter_excludes_other_categories(client, known_policy):
    response = client.get("/policies", params={"category": "Leave"})

    assert response.json() == []


def test_get_policy_by_id(client, known_policy):
    response = client.get(f"/policies/{known_policy['id']}")

    assert response.status_code == 200
    assert response.json()["title"] == "Zebra Quarterly Review Policy"


def test_get_unknown_policy_returns_404(client):
    response = client.get("/policies/999999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Policy not found"}


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

@pytest.mark.parametrize("payload", ["' OR 1=1 --", "') OR 1=1 --"])
def test_sql_injection_attempt_does_not_return_everything(
    client, known_policy, payload
):
    response = client.get("/policies", params={"q": payload})

    assert response.status_code == 200
    assert response.json() == []

def test_leave_search_returns_both_policies_in_id_order(client, two_leave_policies):
    response = client.get("/policies", params={"q": "leave"})

    ids = [policy["id"] for policy in response.json()]
    assert ids == [policy["id"] for policy in two_leave_policies]