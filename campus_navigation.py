import heapq

# ------------------------------------------------------------
# 1. DATA: each road = (from, to, distance m, time min, wheelchair accessible)
#    (time values are sample values; you can change them)
# ------------------------------------------------------------
roads = [
    ("Main Gate", "CSE", 120, 2, True),
    ("Main Gate", "Library", 180, 3, True),
    ("CSE", "Library", 70, 1, False),
    ("CSE", "Canteen", 100, 2, True),
    ("Library", "Auditorium", 80, 1, True),
    ("Canteen", "Auditorium", 50, 1, True),
]

blocked = []        # blocked roads, e.g. ("CSE", "Library")
last_search = None  # remembers the last route asked, to recalculate after a block


def all_places():
    places = []
    for a, b, d, t, acc in roads:
        for p in (a, b):
            if p not in places:
                places.append(p)
    return places


def same_road(a, b, x, y):
    return (a == x and b == y) or (a == y and b == x)


def is_blocked(a, b):
    return any(same_road(a, b, x, y) for x, y in blocked)


# ------------------------------------------------------------
# 2. FIND A ROUTE (one function for both distance and stops)
#    by="distance" -> minimum total distance
#    by="stops"    -> minimum number of locations in between
#    skip          -> extra roads to ignore (used for alternative route)
# ------------------------------------------------------------
def find_route(start, end, wheelchair=False, by="distance", skip=()):
    queue = [(0, start, [start])]  # (cost so far, place, route so far)
    visited = set()

    while queue:
        cost, place, route = heapq.heappop(queue)
        if place == end:
            return route
        if place in visited:
            continue
        visited.add(place)

        for a, b, d, t, acc in roads:
            if a == place:
                nxt = b
            elif b == place:
                nxt = a
            else:
                continue
            if is_blocked(a, b) or any(same_road(a, b, x, y) for x, y in skip):
                continue
            if wheelchair and not acc:
                continue
            if nxt in visited:
                continue
            if by == "distance":
                step = d
            else:
                step = 1 + d / 100000  # 1 per stop; tiny extra picks shorter road on a tie
            heapq.heappush(queue, (cost + step, nxt, route + [nxt]))
    return None


def route_total(route):
    """Total distance (m) and time (min) of a route."""
    dist = 0
    time = 0
    for i in range(len(route) - 1):
        for a, b, d, t, acc in roads:
            if same_road(a, b, route[i], route[i + 1]):
                dist += d
                time += t
    return dist, time


def alternative_route(start, end, wheelchair):
    """Fewest-stops route; if it is the same as the shortest route,
    return the next-best route instead."""
    shortest = find_route(start, end, wheelchair)
    fewest = find_route(start, end, wheelchair, by="stops")
    if fewest != shortest:
        return fewest
    best = None
    for i in range(len(shortest) - 1):  # block each road of the shortest route once
        other = find_route(start, end, wheelchair, skip=[(shortest[i], shortest[i + 1])])
        if other and (best is None or route_total(other)[0] < route_total(best)[0]):
            best = other
    return best


# ------------------------------------------------------------
# 3. SHOW RESULTS
# ------------------------------------------------------------
def print_route(title, route):
    dist, time = route_total(route)
    print("\n" + title)
    print("  Route                  :", " -> ".join(route))
    print("  Total distance         :", dist, "m")
    print("  Travelling time        :", time, "min")
    print("  Intermediate locations :", max(len(route) - 2, 0))


def show_all(start, end, waypoints, wheelchair):
    # mandatory places: find the route leg by leg and join them
    stops = [start] + waypoints + [end]
    full = [start]
    for i in range(len(stops) - 1):
        leg = find_route(stops[i], stops[i + 1], wheelchair)
        if leg is None:
            print("\nNo valid route exists.")
            return
        full += leg[1:]
    if wheelchair:
        print("\n(Wheelchair-accessible roads only)")
    print_route("SELECTED ROUTE (minimum distance)", full)

    if not waypoints:  # alternative route only for direct trips
        fewest = find_route(start, end, wheelchair, by="stops")
        alt = alternative_route(start, end, wheelchair)
        print_route("ROUTE WITH FEWEST INTERMEDIATE LOCATIONS", fewest)
        if alt and alt != fewest:
            print_route("ALTERNATIVE ROUTE", alt)
        elif alt is None:
            print("\nNo alternative route available.")


# ------------------------------------------------------------
# 4. MENU
# ------------------------------------------------------------
def ask_place(question):
    name = input(question).strip().lower()
    for p in all_places():
        if p.lower() == name:
            return p
    print("  Unknown place. Choose from:", ", ".join(all_places()))
    return None


while True:
    print("\n===== CAMPUS NAVIGATION =====")
    print("1. Find route")
    print("2. Block a road")
    print("3. Unblock a road")
    print("4. Add a new road")
    print("5. Show blocked roads")
    print("0. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        print("Places:", ", ".join(all_places()))
        start = ask_place("Start: ")
        end = ask_place("Destination: ")
        if start is None or end is None:
            continue
        waypoints = []
        text = input("Must-visit places in order, separated by commas (Enter to skip): ")
        ok = True
        for w in text.split(","):
            if w.strip():
                found = [p for p in all_places() if p.lower() == w.strip().lower()]
                if found:
                    waypoints.append(found[0])
                else:
                    print("  Unknown place:", w.strip())
                    ok = False
        if not ok:
            continue
        wheelchair = input("Wheelchair-accessible only? (y/n): ").strip().lower() == "y"
        last_search = (start, end, waypoints, wheelchair)
        show_all(*last_search)

    elif choice in ("2", "3"):
        a = ask_place("Road from: ")
        b = ask_place("Road to: ")
        if a is None or b is None:
            continue
        if not any(same_road(a, b, x, y) for x, y, d, t, acc in roads):
            print("  There is no road between", a, "and", b)
            continue
        if choice == "2":
            blocked.append((a, b))
            print("  Road", a, "-", b, "is now BLOCKED.")
        else:
            for x, y in blocked[:]:
                if same_road(a, b, x, y):
                    blocked.remove((x, y))
            print("  Road", a, "-", b, "is now OPEN.")
        if last_search:
            print("\nRecalculating your last route...")
            show_all(*last_search)

    elif choice == "4":
        a = input("Place 1: ").strip()
        b = input("Place 2: ").strip()
        try:
            d = int(input("Distance (m): "))
            t = int(input("Travelling time (min): "))
        except ValueError:
            print("  Please enter numbers.")
            continue
        acc = input("Wheelchair accessible? (y/n): ").strip().lower() == "y"
        roads.append((a, b, d, t, acc))
        print("  Road added.")

    elif choice == "5":
        if not blocked:
            print("  No roads are blocked.")
        for x, y in blocked:
            print("  Blocked:", x, "-", y)

    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("  Invalid choice.")