Create virtual environment:

python -m venv .venv
source .venv/bin/activate 

pip install -r requirements.txt
python -m unittest test_user_cru.py -v
API_TOKEN = "your_token_here"
