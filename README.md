# Course Catalog API

A backend API for a university course catalog built with FastAPI and Pydantic.

## Technologies

- Python
- FastAPI
- Pydantic
- Git and GitHub

## Features

- Get a list of courses.
- Get a course by its ID.
- Filter courses by elective status.
- Sort courses by popularity or title.
- Paginate results.
- Return HTTP 404 when a course is not found.
- Interactive API documentation.

## Project Structure

- `main.py` - API routes and request handling.
- `models.py` - Pydantic Course model.
- `data.py` - Sample courses and helper functions.
- `requirements.txt` - Python dependencies.



### 1

```powershell
py -m venv .venv

### 2

.\.venv\Scripts\Activate.ps1

### 3

python -m pip install -r requirements.txt

### 4

python -m uvicorn main:app --host 127.0.0.1 --port 8000
