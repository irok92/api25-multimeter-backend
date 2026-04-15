from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from starlette import status
import sqlite3
from typing import List

from helpers.dbconnection import DBConnection

import routers.multimeter
import routers.multimeter_data


app = FastAPI(docs_url="/swagger")
app.include_router(routers.multimeter_data.router)
app.include_router(routers.multimeter.router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
