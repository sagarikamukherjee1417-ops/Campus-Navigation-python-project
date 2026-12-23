# Project 19: Campus Navigation with Dynamic Road Restrictions

## Introduction

This is a menu-driven Python program that finds routes between places on a campus. It can find routes by distance or by number of stops, avoid blocked roads, and filter for wheelchair-accessible roads.

## Features

- Finds a route with the minimum total distance
- Finds a route with the fewest intermediate locations
- Shows an alternative route when available
- Blocks and reopens roads
- Recalculates the last route after a road is blocked or reopened
- Supports required stops in the order entered
- Can use wheelchair-accessible roads only
- Allows the user to add a road
- Shows currently blocked roads

## Technologies Used

- Python 3
- Python built-in `heapq` module for the priority queue
- No external packages are required

## How to Run

1. Install Python 3.
2. Open a terminal in the folder containing `campus_navigation.py`.
3. Run:

   ```bash
   python campus_navigation.py
   ```

## Sample Campus Places

The program starts with these places: Main Gate, CSE, Library, Canteen, and Auditorium. The road distances and travel times are sample values for demonstration and can be changed in the `roads` list in `campus_navigation.py`.

## Menu Options

```text
1. Find route
2. Block a road
3. Unblock a road
4. Add a new road
5. Show blocked roads
0. Exit
```

When finding a route, enter a start and destination, then optionally enter required stops and choose whether to use wheelchair-accessible roads only.

## How Route Search Works

The campus is represented as a weighted, undirected graph. Places are locations, and roads connect them. The program uses a priority queue with a Dijkstra-style search to find routes. Blocked roads are skipped, and inaccessible roads are skipped when wheelchair mode is selected.

## Limitations

The campus places, distances, and travel times are sample data. They are not verified campus measurements. Routes can only use roads included in the program or added by the user.
