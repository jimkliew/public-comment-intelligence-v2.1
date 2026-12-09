#!/usr/bin/env python3
"""Start the Public Comment Intelligence FastAPI server.

Usage:
    python run_server.py          # Default port 8000
    python run_server.py 8080     # Custom port
"""

import os
import sys

import uvicorn

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(os.path.join(os.path.dirname(__file__), "backend", ".env"))

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    uvicorn.run(
        "api.main:app",
        host=os.environ.get("HOST", "127.0.0.1"),
        port=port,
        reload=True,
    )
