from jobfeed.feed import load, search

JOBS = load("data/jobs.json")

def test_search_city_alias_and_sorted():
    r = search(JOBS, city="bangalore")
    assert r and all(j["city"] == "Bengaluru" for j in r)
    d = [j["posted_on"] for j in r]
    assert d == sorted(d, reverse=True)

def test_search_role_and_fresher_flag():
    r = search(JOBS, role_contains="ANALYST")
    assert all("analyst" in j["title"].lower() for j in r)
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_search_no_filters_is_fresher_feed():
    assert all(j["experience"] for j in search(JOBS))
