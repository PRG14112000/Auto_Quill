export SECRET_KEY="<your-secret-key>"
pip3 install -r requirements.txt
python3 manage.py makemigrations
python3 manage.py  migrate
python3 manage.py runserver 8080
