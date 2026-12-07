# NOTES
- **Broke 1:** `normalize_city` looked up aliases case-sensitively, so "bangalore"/"Bangalore" mismatched. Now lowercases for lookup, whitespace-collapsed, `.title()` otherwise.
- **Broke 2:** `min_years` took the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3 and freshers were dropped. Now takes the FIRST number.
- **Broke 3:** `dedupe` key was case-sensitive and used the raw city. Now company+title+normalized city, lowercased, so "Delhi"/"New Delhi" and "pune"/"Pune" dupes collapse. Tracking params in url are not part of the key.
- **Added:** `search(jobs, city, role_contains, fresher_only=True)` (city alias-aware, title substring, newest first) and Flask `GET /jobs?city=&q=&fresher_only=` in `app.py`. Extra tests in `tests/test_search.py`; original tests untouched.
- **Threw away:** a URL-based dedupe (utm params) - the spec's key is company+title+city. No frontend track.
- **Not done:** not deployed (no hosting account here); run locally with `pip install -r requirements.txt && python app.py`. `q` only searches title, not company.
