# AI Usage Notes

## 1. What was AI-generated and what I wrote myself

I used ChatGPT (developer assistant) throughout this project. It helped with understanding the assignment, suggested possible implementations, and provided boilerplate code for parts of the app. I reviewed and validated all AI output before including it in the repository.

AI-generated components that were kept with little or no modification:
- Boilerplate Pydantic models and basic validation used in the FastAPI application.
- Standard FastAPI route signatures and response models used as a starting point.
- Test structure and several initial test cases in the repository test suite.

AI-generated components that I reviewed and modified:
- Business logic and data handling in the expense tracker backend — I reviewed the generated code, adjusted how the in-memory store is used, and ensured the behavior for listing, filtering, totals, and deletion was consistent and predictable.
- The README — I edited installation and run instructions to be explicit and clear so the project can be run and tested reliably.
- Tests — I reviewed the tests and ran them locally, fixing minor issues that would prevent them from running in a clean environment.

AI-generated suggestions I intentionally did not adopt as-is:
- A persistent database layer: AI suggested persistence options, but I deliberately kept the in-memory store because the assignment permits it and it simplifies reproducibility for review and testing.

## 2. What I validated, tested, and changed, and why

- Dependency installation: ran `python -m pip install -r requirements.txt` and resolved any environment warnings.
- Server startup: started the server with `python -m uvicorn src.expense_tracker.main:app --port 8001 --log-level warning` and confirmed the `/health` endpoint returned HTTP 200.
- Tests: executed `python -m pytest -q` and confirmed the full suite passed. I kept the tests as the source of truth for expected behavior and used them to validate any changes.
- Edge cases tested manually and via tests:
  - Rejecting non-positive amounts (zero or negative) — validation returns 422.
  - Invalid or missing required fields — validation returns 422.
  - Category filtering is case-insensitive.
  - Totals are computed correctly (overall and by category) and rounded consistently.
  - Deleting an expense removes it from subsequent listings and returns the proper status codes for missing ids.
- Documentation: updated the README to include clear commands for setup, running the app, and executing tests so automated systems can reproduce the results.

## 3. AI-generated code that I rewrote myself

- Where AI-provided utilities or suggestions would have introduced unnecessary complexity (for example, adding a persistence layer or extra infrastructure), I simplified or removed them to keep the project minimal and robust for the assignment scope.
- Adjusted implementation details around item handling and totals to ensure deterministic behavior required by the test suite.

## 4. Design decisions I made (not AI-driven)

- Chose FastAPI and kept the implementation lightweight and modular to match the assignment scope.
- Chose in-memory storage for simplicity, speed, and determinism in tests and automated evaluation.
- Kept route responses and status codes conventional and consistent (201 for creation, 200 for retrieval, 204 for successful deletion, 404 when not found, 422 for validation errors).
- Kept the project structure organized by responsibility across the API, services, repositories, and models rather than placing everything in one file.

## 5. Notes for reviewers

- Tests are the canonical specification: `python -m pytest -q` passes locally.
- To reproduce the verification steps exactly, follow the commands in the README for environment setup, running the app, and testing.
