# 🚀 Task Management App (Django + React)

A full-stack Task Management application built using:

- Backend: Django + Django REST Framework
- Authentication: JWT (SimpleJWT)
- Frontend: React + Axios

----------------------------------------

## 📌 Features

- User Registration & Login
- JWT Authentication
- Role-based access (Admin / User)
- Create Tasks
- View Tasks
- Delete Tasks
- Protected APIs

----------------------------------------

## 🗂 Project Structure

project/
│
├── backend/      
├── frontend/     
├── venv/         
└── node_modules/

----------------------------------------

## ⚙️ Backend Setup (Django)

1. Go to backend folder
cd backend

2. Activate virtual environment
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run migrations
python manage.py makemigrations
python manage.py migrate

5. Start server
python manage.py runserver

Backend runs at:
http://127.0.0.1:8000/

----------------------------------------

## 🎨 Frontend Setup (React)

1. Go to frontend folder
cd frontend

2. Install dependencies
npm install

3. Start React app
npm start

Frontend runs at:
http://localhost:3000/

----------------------------------------

## 🔐 API Endpoints

POST   /api/register/        → Register user  
POST   /api/login/           → Login & get token  
GET    /api/tasks/           → Get tasks  
POST   /api/tasks/create/    → Create task  
DELETE /api/tasks/<id>/      → Delete task  

----------------------------------------

## 🔑 Authentication

Use JWT token in headers:

Authorization: Bearer <your_token>

----------------------------------------

## 🧪 Usage

1. Register a user  
2. Login and get token  
3. Open dashboard  
4. Create, view, delete tasks  

----------------------------------------

## 🛠 Tech Stack

- Django
- Django REST Framework
- SimpleJWT
- React
- Axios

----------------------------------------

## 💡 Future Improvements

- Edit Task
- Change Task Status
- Better UI
- Deployment

----------------------------------------

## 👨‍💻 Author

Vinothkumar

----------------------------------------

## ⭐ If you like this project

Give it a star ⭐