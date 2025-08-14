# Task Management API

A robust Django REST API for managing tasks with user authentication, task CRUD operations, and advanced filtering capabilities.

## Features

### Core Functionality
- **User Authentication**: JWT-based authentication system
- **Task Management**: Full CRUD operations for tasks
- **Task Status Management**: Mark tasks as complete/incomplete
- **User Management**: User registration and profile management
- **Task History**: Track all task modifications

### Advanced Features
- **Filtering**: Filter tasks by status, priority, and due date
- **Sorting**: Sort tasks by due date, priority, or creation date
- **Pagination**: Built-in pagination for large task lists
- **Task Statistics**: Get overview of user's task status
- **Permission System**: Users can only access their own tasks

### Task Properties
- Title (required)
- Description (optional)
- Due Date (must be in the future)
- Priority Level (Low, Medium, High)
- Status (Pending, Completed)
- Creation and completion timestamps

## API Endpoints

### Authentication
- `POST /auth/register/` - User registration
- `POST /auth/login/` - User login (get JWT token)
- `POST /auth/refresh/` - Refresh JWT token
- `GET /auth/profile/` - Get/update user profile

### Tasks
- `GET /api/` - API overview and documentation
- `GET /api/tasks/` - List all user's tasks
- `POST /api/tasks/` - Create a new task
- `GET /api/tasks/{id}/` - Get task details
- `PUT /api/tasks/{id}/` - Update task
- `DELETE /api/tasks/{id}/` - Delete task
- `PATCH /api/tasks/{id}/toggle/` - Toggle task status
- `GET /api/tasks/stats/` - Get task statistics

### Query Parameters
- `status`: Filter by task status (PENDING, COMPLETED)
- `priority`: Filter by priority (LOW, MEDIUM, HIGH)
- `due_date_from`: Filter tasks due after this date
- `due_date_to`: Filter tasks due before this date
- `ordering`: Sort by field (due_date, priority, created_at)

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- virtual environment (recommended)

### Setup Steps
1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd task_management_api
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://localhost:8000/`

## Usage Examples

### User Registration
```bash
curl -X POST http://localhost:8000/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "securepass123",
    "password_confirm": "securepass123",
    "first_name": "Test",
    "last_name": "User"
  }'
```

### User Login
```bash
curl -X POST http://localhost:8000/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "securepass123"
  }'
```

### Create Task
```bash
curl -X POST http://localhost:8000/api/tasks/ \
  -H "Authorization: Bearer <your-jwt-token>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete Project",
    "description": "Finish the Django API project",
    "due_date": "2025-01-20T18:00:00Z",
    "priority": "HIGH"
  }'
```

### Get Tasks with Filtering
```bash
curl -X GET "http://localhost:8000/api/tasks/?status=PENDING&priority=HIGH&ordering=due_date" \
  -H "Authorization: Bearer <your-jwt-token>"
```

## Database Schema

### Task Model
- `id`: Primary key
- `title`: Task title (max 200 chars)
- `description`: Task description (optional)
- `due_date`: When the task is due
- `priority`: Priority level (LOW, MEDIUM, HIGH)
- `status`: Task status (PENDING, COMPLETED)
- `user`: Foreign key to User model
- `created_at`: Task creation timestamp
- `updated_at`: Last update timestamp
- `completed_at`: Completion timestamp (if completed)

### TaskHistory Model
- `id`: Primary key
- `task`: Foreign key to Task model
- `action`: Action performed (created, updated, completed, etc.)
- `timestamp`: When the action occurred
- `notes`: Additional notes about the action

## Security Features

- **JWT Authentication**: Secure token-based authentication
- **User Isolation**: Users can only access their own tasks
- **Permission Classes**: Custom permission system for task ownership
- **Input Validation**: Comprehensive validation for all inputs
- **CORS Support**: Configurable cross-origin resource sharing

## Deployment

### Heroku
1. Create a new Heroku app
2. Set environment variables:
   - `SECRET_KEY`
   - `DEBUG=False`
   - `ALLOWED_HOSTS`
   - `DATABASE_URL`
3. Deploy using Git

### PythonAnywhere
1. Upload your code to PythonAnywhere
2. Set up a virtual environment
3. Install requirements
4. Configure WSGI file
5. Set environment variables

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please open an issue in the GitHub repository.
