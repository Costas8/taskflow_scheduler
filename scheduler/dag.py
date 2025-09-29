from scheduler.task import Task

class DAG:
    """
    Directed Acyclic Graph (DAG) class for managing tasks and their dependencies.
    Each task is represented by a Task object. The DAG handles which tasks are
    ready to run based on completed dependencies.
    """

    def __init__(self):
        """
        Initialize the DAG with two dictionaries:
        - self.tasks: maps task names to Task objects
        - self.dependencies: maps task names to a list of dependent task names
        """
        self.tasks = {}
        self.dependencies = {}

    def add_task(self, task: Task, depends_on=None):
        """
        Add a task to the DAG.
        
        Args:
            task (Task): The Task object to add.
            depends_on (list, optional): List of task names that this task depends on.
                                         Defaults to None.
        
        Raises:
            TypeError: If the task argument is not a Task object.
        """
        if not isinstance(task, Task):
            raise TypeError("add_task expects a Task object")

        # Add the task to the DAG
        self.tasks[task.name] = task

        # Store dependencies (empty list if none provided)
        self.dependencies[task.name] = depends_on or []

    def get_ready_tasks(self, completed_tasks):
        """
        Determine which tasks are ready to execute, based on completed tasks.
        
        Args:
            completed_tasks (set): Set of task names that have already completed.
        
        Returns:
            list: List of Task objects that are ready to run.
        """
        ready = []
        for name, deps in self.dependencies.items():
            # A task is ready if all its dependencies are completed
            if all(d in completed_tasks for d in deps) and name not in completed_tasks:
                ready.append(self.tasks[name])
        return ready

    def __iter__(self):
        """
        Allow iteration over the DAG tasks directly.
        Example:
            for task in dag:
                print(task.name)
        """
        return iter(self.tasks.values())
