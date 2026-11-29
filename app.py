"""
HuggingFace Spaces (Gradio SDK) entrypoint for the RAG Pipeline Optimizer backend.
Mounts a lightweight status page at '/' and exposes all FastAPI endpoints
(/health, /upload, /evaluate, /docs) on port 7860.
"""
import os
import gradio as gr
import uvicorn

from backend.main import app as fastapi_app


with gr.Blocks(title="RAG Pipeline Optimizer — Backend API") as status_page:
    gr.Markdown(
        """
        # RAG Pipeline Optimizer — Backend API
        The FastAPI backend is running on this Space.

        - **Health Check:** `/health`
        - **API Docs (Swagger):** `/docs`
        - **Upload PDF:** `POST /upload`
        - **Evaluate Pipelines:** `POST /evaluate`
        """
    )

app = gr.mount_gradio_app(fastapi_app, status_page, path="/")

if __name__ == "__main__":
    port = int(os.getenv("PORT", "7860"))
    uvicorn.run(app, host="0.0.0.0", port=port)
