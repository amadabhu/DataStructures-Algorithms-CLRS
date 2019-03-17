#implement the activity-selection problem: given a list of (start,
#finish) intervals, pick the maximum-size set of mutually compatible
#activities. Greedy approach: sort by finish time, then keep each
#activity whose start is >= the finish of the last one chosen.

def select_activities(activities: list) -> list:
    if not activities:
        return []
    activities = sorted(activities, key=lambda a: a[1])
    chosen = [activities[0]]
    for s, f in activities[1:]:
        if s >= chosen[-1][1]:
            chosen.append((s, f))
    return chosen


if __name__ == "__main__":
    acts = [
        (1, 4), (3, 5), (0, 6), (5, 7), (3, 9),
        (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16),
    ]
    print("input :", acts)
    print("chosen:", select_activities(acts))
