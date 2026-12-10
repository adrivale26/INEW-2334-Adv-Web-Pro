## Lab 2: API Testing, Validation & Error Handling
A Flask REST API for managing a to-do list. This app allows users to Read, Create, Update, and Delete their tasks while handling errors. 

## Endpoints

| Method | Route | Description | Success | Errors |
|--------|-------|-------------|---------|--------|
| GET | `/api/tasks` | Returns all tasks and a count; allows priority filtering | 200 | none |
| GET | `/api/tasks/<id>` | Returns a single task | 200 | 404 if not found |
| POST | `/api/tasks` | Creates a task; `title` and `priority` are required | 201 | 400 for a missing body or fields, 422 for an invalid title or priority |
| PUT | `/api/tasks/<id>` | Updates a task's `title`, `priority` or `completed` | 200 | 400, 404, 422 |
| DELETE | `/api/tasks/<id>` | Deletes a task | 200 | 404 if not found |

## Testing 
Endpoints are tested using ThunderClient
## Running the App

```bash
python app.py or python3 app.py
```
### Adding Task 
POST  `/api/tasks`<br>
Example Payload: <br>
{"title": "Go shopping" ,"priority": "low", "completed": "true" , "due_date": "2026-10-20"}

