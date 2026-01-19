def safe_productivity_score(tasks_completed, hours_worked):
    try:
        return tasks_completed / hours_worked
    except ZeroDivisionError:
        return "Hours worked cannot be zero"
    except TypeError:
        return "Invalid input"
