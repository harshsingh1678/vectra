@echo off
echo ========================================================
echo Starting RAG Pipeline Optimizer (Local Runner)
echo ========================================================

call .\venv\Scripts\activate

echo [1/2] Starting FastAPI Backend on port 8000...
start "RAG Backend (FastAPI)" cmd /k ".\venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000"

echo Waiting 5 seconds for backend to start...
timeout /t 5 /nobreak >nul

echo [2/2] Starting Streamlit Frontend on port 7860...
start "RAG Frontend (Streamlit)" cmd /k ".\venv\Scripts\streamlit.exe run frontend/app.py --server.port=7860"

echo ========================================================
echo System started!
echo Backend Docs:  http://127.0.0.1:8000/docs
echo Frontend App:  http://localhost:7860
echo ========================================================
pause
