import asyncio
import time

import httpx

BASE_URL = "http://127.0.0.1:8000"


async def test(path: str, users: int) -> None:
    limits = httpx.Limits(max_connections=None)  # don't limit our own requests
    async with httpx.AsyncClient(timeout=60, limits=limits) as client:
        start = time.perf_counter()
        await asyncio.gather(*[client.get(BASE_URL + path) for _ in range(users)])
        print(f"{path:8} {users:3} users: {time.perf_counter() - start:.1f}s")


async def main() -> None:
    for users in [40, 50, 80, 100]:
        await test("/helper", users)
    await test("/good", 1000)


asyncio.run(main())