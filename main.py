import logging
import uvicorn
from dotenv import load_dotenv

import utils.transport
import utils.session
load_dotenv()
logging.basicConfig(level=logging.INFO)

if __name__ == "__main__":
    uvicorn.run(
        "api.app:app",
        host="0.0.0.0",
        port=8081,
        reload=False, 
    )