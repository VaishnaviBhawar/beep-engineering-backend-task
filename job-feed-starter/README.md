
# Job Feed – Python Backend API

A Python-based job feed application developed as part of the Beep Engineering Backend Hiring Task.

This project processes job listings, removes duplicate posts, identifies fresher-friendly opportunities, and provides an API to search jobs by city and job title.

## 1. Project Overview

The application uses a dataset of 325 fictional job posts stored in `data/jobs.json`.

The backend processes the job data and provides a fresher-only job feed with search functionality.

### Key Features

- Job data cleaning and processing
- Fresher job filtering
- City name normalization
- Duplicate job removal
- Job search by city and title
- REST API using Flask
- JSON response format
- Newest-first job sorting

## 2. Technologies Used

- Python
- Flask
- Pytest
- JSON
- REST API
- Git and GitHub

## 3. Project Structure

```text
job-feed-starter/
│
├── data/
│   └── jobs.json
│
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
│
├── tests/
│   └── test_feed.py
│
├── ISSUE.md
├── NOTES.md
├── README.md
└── requirements.txt
```

## 4. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd job-feed-starter
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

If pytest is not included in the requirements:

```bash
pip install pytest
```

## 5. Run the Tests

Execute the following command:

```bash
pytest -q
```

All 6 tests pass successfully after fixing the identified issues.

## 6. Backend Search Function

The project includes a search function in `jobfeed/feed.py`.

```python
search(jobs, city=None, role_contains=None, fresher_only=True)
```

The function supports:

- Filtering jobs by city
- Searching by job title
- Returning fresher-only jobs by default
- Processing normalized city names

## 7. API Usage

The backend provides the following search endpoint:

**Endpoint:**

```http
GET /jobs?city=Pune&q=analyst
```

**Query Parameters:**

| Parameter | Description |
|-----------|-------------|
| city | Filter jobs by city |
| q | Search by job title |

**Example Response:**

```json
[
  {
    "job_id": "J156",
    "title": "Data Analyst",
    "company": "Acme Labs",
    "city": "Pune"
  }
]
```

*The response structure should match the actual API implementation.*

## 8. Project Results

| Metric | Result |
|--------|--------|
| Original job posts | 325 |
| Posts after deduplication | 231 |
| Fresher job posts | 164 |
| Pune analyst search results | 1 |

**Matching Result:** J156 – Data Analyst at Acme Labs.

## 9. Issues Fixed

1. Fixed experience parsing to correctly identify the minimum years of experience.
2. Fixed case-sensitive city normalization.
3. Improved duplicate detection using company, title, and normalized city.

## 10. Current Limitations

- The API runs locally and has not been deployed.
- Search currently checks job titles only, not company names.
- Load testing and malformed-input testing have not been performed.
- The frontend has not been implemented.

## 11. AI Assistance

Claude was used to understand the task, review the starter repository, identify issues, implement code changes, add search functionality and the Flask API, and prepare project documentation.

## 12. Project Status

- Python code fixes completed.
- Search functionality implemented.
- Flask API implemented.
- All 6 tests passing.
- Deployment not completed.

---

**Developed as part of the Beep Engineering Backend Hiring Task.**
