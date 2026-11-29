
# Activate Virtual Environment

'''

source venv/Scripts/activate

'''

# Start the Backend (Terminal 1)

'''

python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000

'''

# Start the Frontend (Terminal 2)
## Click the + icon to open a second Git Bash terminal, then:

'''

source venv/Scripts/activate
streamlit run frontend/app.py --server.port 8501

''''

'''

You can now view your Streamlit app in your browser.
URL: http://127.0.0.1:8501

'''