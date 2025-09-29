import asyncio
from scheduler.logger import log_task_start, log_task_success, log_task_failure

class Task:
    """
    Represents a single task in the DAG.

    Attributes:
        name (str): Name of the task.
        func (callable): The function or coroutine to execute for this task.
        status (str): Current status of the task ('PENDING', 'RUNNING', 'SUCCESS', 'FAILED').
        attempts (int): Number of times the task has been attempted.
        depends_on (list): Names of tasks that this task depends on.
        max_retries (int): Maximum number of retries if the task fails.
        exception (Exception): Stores the last exception if the task fails.
    """

    def __init__(self, name, func, depends_on=None, max_retries=3):
        """
        Initialize the Task object.

        Args:
            name (str): Task name.
            func (callable): Function or coroutine representing the task logic.
            depends_on (list, optional): List of task names that this task depends on.
            max_retries (int, optional): Number of retries allowed if the task fails.
        """
        self.name = name
        self.func = func
        self.status = "PENDING"   # PENDING, RUNNING, SUCCESS, FAILED
        self.attempts = 0
        self.depends_on = depends_on or []
        self.max_retries = max_retries
        self.exception = None

    async def run(self):
        """
        Execute the task asynchronously.

        Execution logic:
            1. If task is already SUCCESS, skip.
            2. Set status to RUNNING and log the start.
            3. Attempt to run the task up to max_retries:
                a. If func returns a coroutine, await it.
                b. On success, set status to SUCCESS and log success.
                c. On failure, set status to FAILED, log failure, and sleep briefly before retry.
            4. After max_retries, if still not successful, log final failure.
        """
        if self.status == "SUCCESS":
            return

        # Mark task as running and log start
        self.status = "RUNNING"
        log_task_start(self.name)

        while self.attempts < self.max_retries:
            try:
                self.attempts += 1
                result = self.func()

                # Await if the function is asynchronous
                if asyncio.iscoroutine(result):
                    await result

                # Task completed successfully
                self.status = "SUCCESS"
                log_task_success(self.name)
                return
            except Exception as e:
                # Handle failure
                self.exception = e
                self.status = "FAILED"
                log_task_failure(self.name, e)
                await asyncio.sleep(0.1)  # brief pause before retry

        # Final failure logging if retries exhausted
        if self.status != "SUCCESS":
            log_task_failure(self.name, self.exception)
