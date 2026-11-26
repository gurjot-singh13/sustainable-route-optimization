
import math
import numpy as np


def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate straight-line geographic distance between two coordinates
    in kilometers using the Haversine formula.
    """
    earth_radius = 6371.0

    lat1, lon1, lat2, lon2 = map(
        math.radians, [lat1, lon1, lat2, lon2]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return earth_radius * c


def create_distance_matrix(locations):
    """
    Create a symmetric distance matrix from a list of coordinates.

    locations: list of (latitude, longitude) tuples.
    Returns: NumPy matrix in kilometers.
    """
    n = len(locations)
    matrix = np.zeros((n, n), dtype=float)

    for i in range(n):
        for j in range(i + 1, n):
            distance = haversine_distance(
                locations[i][0],
                locations[i][1],
                locations[j][0],
                locations[j][1]
            )

            matrix[i][j] = distance
            matrix[j][i] = distance

    return matrix
