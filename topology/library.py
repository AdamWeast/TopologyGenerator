"""Provide functions for topology generation and manipulation."""

from topology.policy import Policy
from topology.state import State
from utils.random_stream import RandomStream


# -- GENERATE DEGREE PERCENTAGES ---------------------------------------------------------------------------------------
def generate_degree_percentages(
    policy: Policy,
    random_stream: RandomStream
) -> None:
    """Generate a randomized percentage distribution across node degrees."""

    # Calculate the number of supported degree categories.
    degree_count: int = policy.max_node_degree - policy.min_node_degree + 1

    # Calculate the percentage points remaining after reserving the minimum
    # for each degree.
    percentage_points: int = 100 - (
        degree_count * policy.min_degree_percentage
    )

    # Initialize a list to store the randomly generated breakpoints.
    breakpoints: list[int] = []

    # Generate the random breakpoints.
    for _ in range(0, degree_count - 1):
        breakpoints.append(random_stream.rand_range(0, percentage_points))

    # Sort the breakpoints in ascending order.
    breakpoints.sort()

    # Include the starting and ending boundaries.
    breakpoints.insert(0, 0)
    breakpoints.append(percentage_points)

    # Resize the percentage list to match the supported degree count.
    policy.node_degree_percentages = [0] * degree_count

    # Calculate each degree's percentage from consecutive breakpoints.
    for index in range(0, degree_count):
        policy.node_degree_percentages[index] = (
            breakpoints[index + 1]
            - breakpoints[index]
            + policy.min_degree_percentage
        )