from fastmcp import FastMCP
from src.database import initialize_database, get_connection

# Initialize MCP server
mcp = FastMCP("Personal Productivity Server")


# 1. Greet User
@mcp.tool()
def greet_user(name: str) -> str:
    """Greet the user by their name."""
    return f"Hello {name}! Welcome to your Productivity MCP Server."


# 2. Add Task
@mcp.tool()
def add_task(
    title: str,
    description: str = "",
    priority: str = "Medium"
) -> dict:
    """Add a new productivity task to the database."""

    if not title.strip():
        return {
            "success": False,
            "message": "Task title cannot be empty."
        }

    priority = priority.strip().capitalize()

    if priority not in ["Low", "Medium", "High"]:
        return {
            "success": False,
            "message": "Priority must be Low, Medium, or High."
        }

    conn = get_connection()

    cursor = conn.execute(
        """
        INSERT INTO tasks (title, description, priority)
        VALUES (?, ?, ?)
        """,
        (title.strip(), description.strip(), priority)
    )

    task_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return {
        "success": True,
        "task_id": task_id,
        "title": title.strip(),
        "priority": priority,
        "status": "Pending",
        "message": "Task added successfully!"
    }


# 3. Get All Tasks
@mcp.tool()
def get_all_tasks() -> dict:
    """Retrieve all productivity tasks from the database."""

    conn = get_connection()

    cursor = conn.execute(
        "SELECT * FROM tasks ORDER BY created_at DESC"
    )

    tasks = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return {
        "success": True,
        "total_tasks": len(tasks),
        "tasks": tasks
    }


# 4. Complete Task
@mcp.tool()
def complete_task(task_id: int) -> dict:
    """Mark an existing task as completed."""

    conn = get_connection()

    cursor = conn.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    )

    task = cursor.fetchone()

    if task is None:
        conn.close()
        return {
            "success": False,
            "message": f"Task with ID {task_id} not found."
        }

    if task["status"] == "Completed":
        conn.close()
        return {
            "success": False,
            "message": "Task is already completed."
        }

    conn.execute(
        "UPDATE tasks SET status = ? WHERE id = ?",
        ("Completed", task_id)
    )

    conn.commit()
    conn.close()

    return {
        "success": True,
        "task_id": task_id,
        "status": "Completed",
        "message": "Task marked as completed successfully!"
    }


# 5. Delete Task
@mcp.tool()
def delete_task(task_id: int) -> dict:
    """Delete an existing task from the database."""

    conn = get_connection()

    cursor = conn.execute(
        "SELECT id FROM tasks WHERE id = ?",
        (task_id,)
    )

    task = cursor.fetchone()

    if task is None:
        conn.close()
        return {
            "success": False,
            "message": f"Task with ID {task_id} not found."
        }

    conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return {
        "success": True,
        "task_id": task_id,
        "message": "Task deleted successfully!"
    }
        # 6. Get Pending Tasks
@mcp.tool()
def get_pending_tasks() -> dict:
    """Retrieve only pending productivity tasks."""

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT * FROM tasks
        WHERE status = ?
        ORDER BY created_at DESC
        """,
        ("Pending",)
    )

    tasks = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return {
        "success": True,
        "total_pending_tasks": len(tasks),
        "tasks": tasks
    }
        # 7. Search Tasks
@mcp.tool()
def search_tasks(keyword: str) -> dict:
    """Search productivity tasks by title or description."""

    if not keyword.strip():
        return {
            "success": False,
            "message": "Search keyword cannot be empty."
        }

    conn = get_connection()

    search_term = f"%{keyword.strip()}%"

    cursor = conn.execute(
        """
        SELECT * FROM tasks
        WHERE title LIKE ? OR description LIKE ?
        ORDER BY created_at DESC
        """,
        (search_term, search_term)
    )

    tasks = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return {
        "success": True,
        "keyword": keyword,
        "total_results": len(tasks),
        "tasks": tasks
    }
        # 8. Get Productivity Statistics
@mcp.tool()
def get_productivity_stats() -> dict:
    """Get overall productivity statistics."""

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT
            COUNT(*) AS total_tasks,
            SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END) AS pending_tasks,
            SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END) AS completed_tasks,
            SUM(CASE WHEN priority = 'High' THEN 1 ELSE 0 END) AS high_priority_tasks
        FROM tasks
        """
    )

    stats = dict(cursor.fetchone())

    conn.close()

    total = stats["total_tasks"]
    completed = stats["completed_tasks"] or 0

    completion_percentage = (
        round((completed / total) * 100, 2) if total > 0 else 0
    )

    return {
        "success": True,
        "total_tasks": total,
        "pending_tasks": stats["pending_tasks"] or 0,
        "completed_tasks": completed,
        "high_priority_tasks": stats["high_priority_tasks"] or 0,
        "completion_percentage": completion_percentage
    }
        # 9. Resource: All Tasks
@mcp.resource("tasks://all")
def all_tasks_resource() -> str:
    """Provide all productivity tasks as a resource."""

    conn = get_connection()
    cursor = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC")
    tasks = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return str(tasks)


# 10. Resource: Pending Tasks
@mcp.resource("tasks://pending")
def pending_tasks_resource() -> str:
    """Provide pending productivity tasks as a resource."""

    conn = get_connection()
    cursor = conn.execute(
        "SELECT * FROM tasks WHERE status = 'Pending'"
    )
    tasks = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return str(tasks)


# 11. Resource: Completed Tasks
@mcp.resource("tasks://completed")
def completed_tasks_resource() -> str:
    """Provide completed productivity tasks as a resource."""

    conn = get_connection()
    cursor = conn.execute(
        "SELECT * FROM tasks WHERE status = 'Completed'"
    )
    tasks = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return str(tasks)
        # 12. Prompt: Daily Planner
@mcp.prompt()
def daily_planner() -> str:
    """Generate a daily plan based on pending productivity tasks."""

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT title, description, priority
        FROM tasks
        WHERE status = 'Pending'
        ORDER BY
            CASE priority
                WHEN 'High' THEN 1
                WHEN 'Medium' THEN 2
                WHEN 'Low' THEN 3
            END
        """
    )

    tasks = cursor.fetchall()
    conn.close()

    if not tasks:
        return "There are no pending tasks. Enjoy your free time!"

    task_details = "\n".join(
        [
            f"- {task['title']} | Priority: {task['priority']} | "
            f"Description: {task['description']}"
            for task in tasks
        ]
    )

    return f"""
You are a personal productivity assistant.

Create a practical daily schedule based on these pending tasks:

{task_details}

Instructions:
1. Prioritize High priority tasks.
2. Organize tasks in a logical order.
3. Suggest realistic time blocks.
4. Include short breaks.
5. Provide a clear daily action plan.
"""
        # 13. Prompt: Productivity Review
@mcp.prompt()
def productivity_review() -> str:
    """Generate a productivity review based on completed and pending tasks."""

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT title, priority, status
        FROM tasks
        ORDER BY created_at DESC
        """
    )

    tasks = cursor.fetchall()
    conn.close()

    if not tasks:
        return "No tasks found. Start adding tasks to track your productivity."

    task_details = "\n".join(
        [
            f"- {task['title']} | Priority: {task['priority']} | "
            f"Status: {task['status']}"
            for task in tasks
        ]
    )

    return f"""
You are a productivity analyst.

Review the user's productivity based on these tasks:

{task_details}

Provide:
1. Total tasks and their completion status.
2. Analysis of completed tasks.
3. Analysis of pending tasks.
4. Productivity strengths and weaknesses.
5. Suggestions to improve task completion.
6. Three actionable recommendations for tomorrow.

Be practical, constructive, and specific.
"""
        # 14. Prompt: Task Prioritizer
@mcp.prompt()
def task_prioritizer() -> str:
    """Generate instructions to prioritize pending productivity tasks."""

    conn = get_connection()

    cursor = conn.execute(
        """
        SELECT title, description, priority
        FROM tasks
        WHERE status = 'Pending'
        ORDER BY
            CASE priority
                WHEN 'High' THEN 1
                WHEN 'Medium' THEN 2
                WHEN 'Low' THEN 3
            END
        """
    )

    tasks = cursor.fetchall()
    conn.close()

    if not tasks:
        return "There are no pending tasks to prioritize."

    task_details = "\n".join(
        [
            f"- {task['title']} | Priority: {task['priority']} | "
            f"Description: {task['description']}"
            for task in tasks
        ]
    )

    return f"""
You are an intelligent task prioritization assistant.

Analyze these pending tasks:

{task_details}

Your responsibilities:

1. Rank tasks from highest to lowest priority.
2. Explain why each task should be completed in that order.
3. Identify tasks that are urgent or important.
4. Suggest which tasks can be postponed.
5. Create a practical execution order.

Provide clear and actionable recommendations.
"""


# Run MCP Server
if __name__ == "__main__":
    initialize_database()
    mcp.run()