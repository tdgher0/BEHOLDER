from exhibition.daily import due


def test_scheduled_retry():
    stamp = {"month": "2027-01"}
    assert not due("schedule", "2027-01-01", stamp)
    assert not due("schedule", "2027-01-31", stamp)
    assert due("schedule", "2027-02-01", stamp)
    assert due("schedule", "2027-01-01", {})
    assert due("workflow_dispatch", "2027-01-01", stamp)
