import asyncio

class Executor:
    """
    Executor class for running tasks in a DAG asynchronously.
    It continuously checks for ready tasks and executes them.
    """

    def __init__(self, dag):
        """
        Initialize the Executor.

        Args:
            dag (DAG): The DAG instance containing tasks and dependencies.
        """
        self.dag = dag  # Store the DAG
        self.completed_tasks = set()  # Keep track of completed task names

    async def run(self):
        """
        Run the tasks in the DAG asynchronously.
        Continuously checks which tasks are ready to run (dependencies satisfied),
        executes them, and updates the completed tasks set.

        Logic:
            1. While not all tasks are completed:
                a. Get tasks ready to run from the DAG
                b. If any tasks are ready, run them asynchronously using asyncio.gather
                c. Mark completed tasks
                d. If no tasks are ready, wait briefly and check again
        """
        while len(self.completed_tasks) < len(self.dag.tasks):
            # Determine tasks whose dependencies are all satisfied
            ready_tasks = self.dag.get_ready_tasks(self.completed_tasks)

            if ready_tasks:
                # Run all ready tasks concurrently
                await asyncio.gather(*[task.run() for task in ready_tasks])

                # Mark tasks as completed
                for task in ready_tasks:
                    self.completed_tasks.add(task.name)
            else:
                # No ready tasks; wait briefly to avoid busy-waiting
                await asyncio.sleep(0.1)
