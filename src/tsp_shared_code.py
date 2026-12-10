import math
import random

import matplotlib.pyplot as plt
import pandas as pd

cities_coords = []


def load_cities(file_path, n_cities=None):
    """
    fn 0.1
    Load city coordinates from the given CSV file into cities_coords.
    """
    df = pd.read_csv(file_path)
    coordinates = list(zip(df["X"], df["Y"]))
    if n_cities is not None:
        coordinates = coordinates[:n_cities]
    cities_coords.clear()
    cities_coords.extend(coordinates)


def calculate_distance(city_a, city_b):
    """
    fn 0.2
    Calculate and return the distance between two cities.
    Euclidean distance
    """
    x1, y1 = cities_coords[city_a]
    x2, y2 = cities_coords[city_b]
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def get_total_distance(route):
    """
    fn 0.3
    Return the length of a route, including the trip back to the start.
    """
    total = 0

    for i in range(len(route) - 1):
        total = total + calculate_distance(route[i], route[i + 1])  # fn 0.2

    total = total + calculate_distance(route[-1], route[0])  # fn 0.2
    return total


def random_route(n):
    """
    fn 0.4
    Generate a random order of the cities.
    """
    route = list(range(n))
    random.shuffle(route)
    return route


def swap_cities(route, i, j):
    """
    fn 0.5
    Swap two cities within the route.
    """
    new_route = route.copy()
    new_route[i], new_route[j] = new_route[j], new_route[i]
    return new_route


def swap_neighbour(route):
    """
    fn 0.6
    Return the route with two random cities swapped,
    keeping the first city fixed.
    """
    i, j = random.sample(range(1, len(route)), 2)
    return swap_cities(route, i, j)  # fn 0.5


def plot_route(route, title="Route"):
    """
    fn 0.7
    Draw the route and show its length in the title.
    """
    order = route + [route[0]]
    xs = [cities_coords[city][0] for city in order]
    ys = [cities_coords[city][1] for city in order]
    plt.figure(figsize=(6, 6))
    plt.plot(xs, ys, "o-")
    plt.title(f"{title}: length {get_total_distance(route):.1f}")  # fn 0.3
    plt.show()