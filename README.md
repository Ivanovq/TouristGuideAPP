#  **Tourist Guide**

Tourist Guide is a Django-based web app for exploring cities, sharing experiences, and chatting with a local-friendly bot.

##  **Features**
- Browse cities and locations
- Add experiences with images and maps
- User registration and profile editing
- Chatbot for local tips

## Setup Instructions

### 1. Install Python

Download and install Python 3.10+;
Make sure to check “Add Python to PATH” during installation.

### 2. Create and activate virtual environment


python -m venv venv
source venv/bin/activate      On Windows: venv\Scripts\activate 

### 3.Install dependencies 
pip install -r requirements.txt

### 4.Apply migrations
python manage.py migrate

### 5.Run the server
python manage.py runserver
