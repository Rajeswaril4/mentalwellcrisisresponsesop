"""Application entrypoint launching the FastAPI REST API + Gradio Dashboard."""
import argparse
import os
import uvicorn

from api.app import create_full_app


def main():
    parser = argparse.ArgumentParser(description="Crisis SOP Pipeline Web Application")
    parser.add_argument("--host", default=os.environ.get("HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8000")))
    args = parser.parse_args()
    app = create_full_app()
    uvicorn.run(app, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
