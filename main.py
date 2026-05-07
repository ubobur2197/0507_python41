import asyncio
import time
from typing import Callable, Any

class AsyncTaskRunner:
    def __init__(self, max_workers: int):
        self.max_workers = max_workers
        self.tasks = []

    def add_task(self, task: Callable[[], Any]):
        self.tasks.append(task)

    async def run_tasks(self):
        tasks = [task() for task in self.tasks]
        await asyncio.gather(*tasks)

    async def run_task(self, task: Callable[[], Any]):
        await task()

    def run(self):
        loop = asyncio.get_event_loop()
        loop.run_until_complete(self.run_tasks())

async def example_task1():
    await asyncio.sleep(2)
    print("Task 1 finished")

async def example_task2():
    await asyncio.sleep(3)
    print("Task 2 finished")

async def example_task3():
    await asyncio.sleep(1)
    print("Task 3 finished")

def main():
    task_runner = AsyncTaskRunner(5)
    task_runner.add_task(example_task1)
    task_runner.add_task(example_task2)
    task_runner.add_task(example_task3)
    task_runner.run()

if __name__ == "__main__":
    main()

class AdvancedTaskRunner(AsyncTaskRunner):
    def __init__(self, max_workers: int, max_retries: int):
        super().__init__(max_workers)
        self.max_retries = max_retries

    async def run_task_with_retry(self, task: Callable[[], Any]):
        retries = 0
        while retries < self.max_retries:
            try:
                await task()
                break
            except Exception as e:
                retries += 1
                print(f"Task failed with error: {e}")
        else:
            print("Task failed after max retries")

    async def run_tasks_with_retry(self):
        tasks = [self.run_task_with_retry(task) for task in self.tasks]
        await asyncio.gather(*tasks)

    def run_with_retry(self):
        loop = asyncio.get_event_loop()
        loop.run_until_complete(self.run_tasks_with_retry())

async def example_task_with_retry():
    import random
    if random.random() < 0.5:
        raise Exception("Task failed")
    await asyncio.sleep(1)
    print("Task finished")

def main_with_retry():
    task_runner = AdvancedTaskRunner(5, 3)
    task_runner.add_task(example_task_with_retry)
    task_runner.run_with_retry()

if __name__ == "__main__":
    main_with_retry()