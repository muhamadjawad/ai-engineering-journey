import asyncio
import time


async def ask_llm(question: str) -> str:
    await asyncio.sleep(2)  # pretend the LLM takes 2 seconds
    return f"Answer to {question}"


async def main() -> None:
    questions = ["Q1", "Q2", "Q3"]

    # One by one
    start = time.perf_counter()
    for q in questions:
         ask_llm(q)
    print(f"One by one: {time.perf_counter() - start:.1f}s")

    # All together
    start = time.perf_counter()
    answers = await asyncio.gather(*[ask_llm(ques) for ques in questions])
    # answers = await asyncio.gather(*[ask_llm(q) for q in questions])
    print(f"Parallel: {time.perf_counter() - start:.1f}s")
    print(answers)


asyncio.run(main())