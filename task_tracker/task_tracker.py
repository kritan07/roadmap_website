"""# Task Tracker – Short Summary

Task Tracker is a beginner-level CLI project used to create and manage a to-do list. It allows users to add, update, delete, and view tasks using command-line commands.

**Main Features:**
1. Add new tasks.
2. Update existing tasks.
3. Delete tasks.
4. Mark tasks as todo, in-progress, or done.
5. Display all tasks or filter tasks by status.

**Task Properties:**
- id: Unique task number.
- description: Details of the task.
- status: Current task status.
- createdAt: Date and time of creation.
- updatedAt: Date and time of last update.

**Example Commands:**

```bash
# Adding a new task
task-cli add "Buy groceries"

# Output: Task added successfully (ID: 1)

# Updating a task
task-cli update 1 "Buy groceries and cook dinner"

# Deleting a task
task-cli delete 1

# Marking a task as in progress
task-cli mark-in-progress 1

# Marking a task as done
task-cli mark-done 1

# Listing all tasks
task-cli list

# Listing tasks by status
task-cli list done
task-cli list todo
task-cli list in-progress
```

**Requirements:**
- Store tasks in a JSON file.
- Accept user input through command-line arguments.
- Automatically create the JSON file if it does not exist.
- Use built-in filesystem modules.
- Handle errors properly without external libraries.

**Learning Outcomes:**
Learn file handling, JSON, command-line arguments, user input, and basic programming concepts.

**Goal:** Build a simple CLI application to manage daily tasks efficiently."""