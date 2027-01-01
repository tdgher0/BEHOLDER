from exhibition.daily import due


def test_scheduled_retry():
    stamp = {"day": "2027-01-01"}
    assert not due("schedule", "2027-01-01", stamp)
    assert due("schedule", "2027-01-02", stamp)
    assert due("schedule", "2027-01-01", {})
    assert due("workflow_dispatch", "2027-01-01", stamp)
