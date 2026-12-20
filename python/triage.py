requests = [
 {"id": 1, "title": "Cannot log in", "priority": "high"},
 {"id": 2, "title": "Charged twice", "priority": "medium"},
 {"id": 3, "title": "Change account email", "priority": "low"},
 {"id": 4, "title": "Website is down", "priority": "high"},
]
    
def count_by_priority(items):
 counts = {}
 for item in items:
     priority = item["priority"]
     counts[priority] = counts.get(priority, 0) + 1
 return counts
print(count_by_priority(requests))