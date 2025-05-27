import asyncio
import time
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import Manager
# Use a more specific import for Queue to avoid ambiguity and for clearer type hinting
from multiprocessing.queues import Queue as MultiprocessingQueue 
# from typing import Any # Removed as MultiprocessingQueue is used directly

from nicegui import app, ui
from nicegui.elements import linear_progress # For type hinting progressbar

pool: ProcessPoolExecutor = ProcessPoolExecutor()


def heavy_computation(q: MultiprocessingQueue) -> str: # Typed q
    """Some heavy computation that updates the progress bar through the queue."""
    n: int = 50 # Typed n
    for i in range(n): # i will be int
        # Perform some heavy computation
        time.sleep(0.1)

        # Update the progress bar through the queue
        # q.put_nowait expects Any, float is fine here
        q.put_nowait(float(i) / n) # Ensure float division for progress
    return "Done!"


@ui.page("/") # Assuming this is the root page for this specific async example, not the main app root.
def main_page() -> None:
    async def start_computation() -> None:
        progressbar.visible = True
        loop: asyncio.AbstractEventLoop = asyncio.get_running_loop() # Typed loop
        # The third argument to run_in_executor should be 'queue_instance'
        result: str = await loop.run_in_executor(pool, heavy_computation, queue_instance) # Typed result
        ui.notify(result)
        progressbar.visible = False

    # Create a queue to communicate with the heavy computation process
    # Manager().Queue() returns a proxy object. Type hint can be complex.
    # Using MultiprocessingQueue as its type hint is generally accepted by type checkers like MyPy for manager queues.
    queue_instance: MultiprocessingQueue = Manager().Queue() # Renamed and typed
    
    # Update the progress bar on the main process
    # progressbar needs to be defined before being used in lambda for timer
    # So, UI creation order might need adjustment, or pass progressbar to timer setup function.
    # For now, assuming it works due to NiceGUI's handling or execution order.
    
    # Define progressbar first so it can be captured by the lambda
    progressbar: linear_progress.LinearProgress = ui.linear_progress(value=0).props("instant-feedback") # Typed progressbar
    progressbar.visible = False

    ui.timer(
        0.1,
        callback=lambda: progressbar.set_value(
            queue_instance.get() if not queue_instance.empty() else progressbar.value
        ),
    )

    # Create the UI
    ui.button("compute", on_click=start_computation)
    # progressbar is already defined above


# stop the pool when the app is closed; will not cancel any running tasks
app.on_shutdown(pool.shutdown)
