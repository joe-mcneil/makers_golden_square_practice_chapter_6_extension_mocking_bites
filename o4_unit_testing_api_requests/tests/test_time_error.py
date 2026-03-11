from unittest.mock import Mock
from o4_unit_testing_api_requests.lib.time_error import TimeError
import time


def test_time_error_returns_difference_between_current_and_local_time():
    requester_mock = Mock()
    response_mock = Mock()
    requester_mock.get.return_value = response_mock
    response_mock.json.return_value = {
        "unixtime": 1771525094
    }
    time_mock = Mock()
    time_mock.time.return_value = 1771525094.5

    time_pedant = TimeError(requester_mock, time_mock)

    assert time_pedant.error() == -0.5

def test_time_error_returns_approximate_time_difference_with_real_local_time():
    requester_mock = Mock()
    response_mock = Mock()

    requester_mock.get.return_value = response_mock
    response_mock.json.return_value = {
        "unixtime": time.time()                 # This is proxying for an actual time value from the API
    }

    time_pedant = TimeError(requester_mock)     # We don't pass in a mock for time here

    assert abs(time_pedant.error()) < 0.0001    # The time.time() instances are called at different places
                                                # -> within the code, meaning they'll be slightly different.
                                                # -> This checks they're within 0.1 milliseconds of each other.

