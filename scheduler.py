# Event Scheduler Implementation

def can_attend_all(events):
    # Sort events by start time
    events.sort(key=lambda x: x[0])
    for i in range(len(events) - 1):
        # If current end time > next start time, there is an overlap
        if events[i][1] > events[i+1][0]:
            return False
    return True

def min_rooms_required(events):
    if not events: return 0
    # Separate starts and ends and sort them
    starts = sorted([e[0] for e in events])
    ends = sorted([e[1] for e in events])
    
    rooms, max_rooms = 0, 0
    s, e = 0, 0
    
    while s < len(events):
        if starts[s] < ends[e]:
            rooms += 1
            s += 1
        else:
            rooms -= 1
            e += 1
        max_rooms = max(max_rooms, rooms)
    return max_rooms

# Testing the code
if __name__ == "__main__":
    events = [(9, 10), (10, 11), (11, 12)]
    print(f"Can attend all: {can_attend_all(events)}")       # Output: True
    print(f"Rooms required: {min_rooms_required(events)}")    # Output: 1