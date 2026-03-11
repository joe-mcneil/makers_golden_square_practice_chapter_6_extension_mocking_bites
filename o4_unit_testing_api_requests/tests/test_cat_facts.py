from unittest.mock import Mock
from o4_unit_testing_api_requests.lib.cat_facts import CatFacts

def test_cat_facts_returns_dummy_fact():
    requester_mock = Mock()
    response_mock = Mock()
    requester_mock.get.return_value = response_mock
    response_mock.json.return_value = {
        "fact": "Cats originate from the Cat Dimension."
    }
    cat_autist = CatFacts(requester_mock)

    assert cat_autist.provide() == "Cat fact: Cats originate from the Cat Dimension."