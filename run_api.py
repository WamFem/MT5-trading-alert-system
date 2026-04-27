"""
Run the backend API.

Command:
python run_api.py
"""

import uvicorn

from src.api.main import app
from src.core.config import settings
from src.core.logging_config import configure_logging


def main() -> None:
    configure_logging()

    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        reload=False,
    )


if __name__ == "__main__":
    main()



"""to run the api run the following command:
python run_api.py
"""