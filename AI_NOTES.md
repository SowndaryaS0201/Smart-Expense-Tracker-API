# AI Notes

## What was AI-assisted
- The initial FastAPI project structure, API routes, and test scaffolding were generated with AI assistance.
- The layered architecture was chosen to separate domain models, repository logic, services, and API endpoints clearly.

## What I validated and changed
- I adjusted the generated API to use in-memory storage with a simple repository/service pattern so it is easy to understand and test.
- I verified the endpoints and test flow locally by running the test suite and fixing any issues found.

## Suggestions I did not use
- I did not add a database dependency because the prompt explicitly allows in-memory or JSON storage and keeping the app lightweight is preferable for this task.
