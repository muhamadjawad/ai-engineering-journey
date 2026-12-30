import asyncio
import time

from fastapi import FastAPI

app = FastAPI()


@app.get("/good")
async def good():
    await asyncio.sleep(2)  # waits, but lets others in
    return "good"


@app.get("/bad")
async def bad():
    time.sleep(2)  # blocks everyone
    return "bad"


@app.get("/helper")
def helper():
    time.sleep(2)  # blocks only its own thread
    return "helper"