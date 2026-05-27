BookLoop — Campus Textbook Exchange

Setup

1. Clone the repository

2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run database migrations
cd bookloop_project
python manage.py migrate

5. Start the development server
python manage.py runserver

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

