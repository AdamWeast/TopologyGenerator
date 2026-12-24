"""Provide functions for topology generation and manipulation."""

from topology.policy import Policy
from topology.state import State
from topology.node import Node
from utils.random_stream import RandomStream


# -- GENERATE TOPOLOGY ------------------------------------------------------------------------------------------------
def generate_topology(
    policy: Policy,
    state: State,
    random_stream: RandomStream
) -> None:
    """Generate the topology policy and construct its corresponding state."""

    # Generate the topology policy and retrieve its degree sequence.
    degree_sequence: list[int] = generate_topology_policy(
        policy,
        random_stream
    )

    # Construct the topology state using the generated degree sequence.
    generate_topology_state(
        state,
        degree_sequence
    )


# -- GENERATE TOPOLOGY POLICY ------------------------------------------------------------------------------------------
def generate_topology_policy(
    policy: Policy,
    random_stream: RandomStream
) -> list[int]:
    """Generate the topology policy and its corresponding degree sequence."""

    # Generate the target number of nodes within the policy limits.
    policy.target_node_count = random_stream.rand_range(
        policy.min_node_count,
        policy.max_node_count
    )

    # Generate the percentage distribution across node degrees.
    generate_degree_percentages(
        policy,
        random_stream
    )

    # Generate the node counts for each degree category.
    degree_counts: list[int] = []

    generate_degree_counts(
        policy,
        degree_counts
    )

    # Correct the degree distribution if its total degree sum is odd.
    resolve_degree_sum_parity(
        policy,
        degree_counts
    )

    # Expand the degree counts into the completed degree sequence.
    return generate_degree_sequence(
        policy,
        degree_counts
    )


# -- GENERATE DEGREE PERCENTAGES ---------------------------------------------------------------------------------------
def generate_degree_percentages(
    policy: Policy,
    random_stream: RandomStream
) -> None:
    """Generate a randomized percentage distribution across node degrees."""

    # Calculate the number of supported degree categories.
    degree_count: int = policy.max_node_degree - policy.min_node_degree + 1

    # Calculate the percentage points remaining after reserving the minimum for each degree.
    percentage_points: int = 100 - (degree_count * policy.min_degree_percentage)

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


# -- GENERATE DEGREE COUNTS --------------------------------------------------------------------------------------------
def generate_degree_counts(
    policy: Policy,
    degree_counts: list[int]
) -> None:
    """Generate node counts from the configured degree percentages."""

    # Initialize the degree counts list with one entry per degree category.
    degree_counts[:] = [0] * len(policy.node_degree_percentages)

    # Initialize a list to store the remainder for each degree category.
    degree_count_remainders: list[int] = [0] * len(policy.node_degree_percentages)

    # Initialize the number of nodes assigned.
    assigned_node_count: int = 0

    # Calculate the initial node counts and remainders for each degree category.
    for index in range(0, len(policy.node_degree_percentages)):

        # Calculate the percentage multiplied by the target node count.
        product: int = policy.node_degree_percentages[index] * policy.target_node_count

        # Assign the whole-number portion of the calculated node count.
        degree_counts[index] = product // 100

        # Store the remainder for distributing the remaining nodes.
        degree_count_remainders[index] = product % 100

        # Track the number of nodes assigned.
        assigned_node_count += degree_counts[index]

    # Calculate how many nodes remain unassigned.
    remaining_node_count: int = policy.target_node_count - assigned_node_count

    # Distribute the remaining nodes based on the largest remainders.
    while remaining_node_count > 0:

        # Initialize the index and value of the largest remainder.
        largest_remainder_index: int = -1
        largest_remainder: int = -1

        # Find the category with the largest remaining remainder.
        for index in range(0, len(degree_count_remainders)):
            if degree_count_remainders[index] > largest_remainder:
                largest_remainder = degree_count_remainders[index]
                largest_remainder_index = index

        # Assign one additional node to the selected degree category.
        degree_counts[largest_remainder_index] += 1

        # Exclude the selected remainder from subsequent iterations.
        degree_count_remainders[largest_remainder_index] = -1

        # Decrement the number of remaining nodes.
        remaining_node_count -= 1


# -- RESOLVE DEGREE SUM PARITY -----------------------------------------------------------------------------------------
def resolve_degree_sum_parity(
    policy: Policy,
    degree_counts: list[int]
) -> None:
    """Correct odd degree sums while minimizing distribution deviation."""

    # Initialize the count of nodes belonging to odd-degree categories.
    odd_degree_node_count: int = 0

    # Count all nodes belonging to odd-degree categories.
    for index in range(0, len(degree_counts)):

        # Convert the list index into its corresponding node degree.
        degree: int = policy.min_node_degree + index

        # Only odd-degree categories contribute to the parity check.
        if degree % 2 != 0:
            odd_degree_node_count += degree_counts[index]

    # Only correct the distribution if the degree sum has odd parity.
    if odd_degree_node_count % 2 != 0:

        # Initialize the best transfer indices and the minimum-deviation search.
        best_source_index: int = -1
        best_destination_index: int = -1
        best_deviation_change: int = 0xFFFFFFFF

        # Examine each degree category as a possible source.
        for source_index in range(0, len(degree_counts)):

            # A category cannot give away a node if it contains none.
            if degree_counts[source_index] == 0:
                continue

            # Calculate the ideal node count multiplied by 100 to preserve fractional precision.
            source_product: int = policy.node_degree_percentages[source_index] * policy.target_node_count

            # Calculate the source's signed deviation from its ideal node count.
            source_deviation: int = degree_counts[source_index] * 100 - source_product

            # Calculate how removing one node changes the source's absolute deviation.
            source_deviation_change: int = abs(source_deviation - 100) - abs(source_deviation)

            # Examine each degree category as a possible destination.
            for destination_index in range(0, len(degree_counts)):

                # Skip equal-parity indices because their degrees cannot correct the degree sum.
                if source_index % 2 == destination_index % 2:
                    continue

                # Calculate the destination's ideal node count multiplied by 100.
                destination_product: int = policy.node_degree_percentages[destination_index] * policy.target_node_count

                # Calculate the destination's signed deviation from its ideal node count.
                destination_deviation: int = degree_counts[destination_index] * 100 - destination_product

                # Calculate how adding one node changes the destination's absolute deviation.
                destination_deviation_change: int = abs(destination_deviation + 100) - abs(destination_deviation)

                # Combine both changes to measure the transfer's total effect.
                total_deviation_change: int = source_deviation_change + destination_deviation_change

                # Keep the transfer that produces the smallest change in absolute deviation.
                if total_deviation_change < best_deviation_change:

                    # Store the new minimum and corresponding transfer indices.
                    best_deviation_change = total_deviation_change
                    best_source_index = source_index
                    best_destination_index = destination_index

        # Apply the best transfer while preserving the total node count.
        if best_source_index != -1 and best_destination_index != -1:

            # Remove one node from the selected source category.
            degree_counts[best_source_index] -= 1

            # Add that node to the selected destination category.
            degree_counts[best_destination_index] += 1


# -- GENERATE DEGREE SEQUENCE ------------------------------------------------------------------------------------------
def generate_degree_sequence(
    policy: Policy,
    degree_counts: list[int]
) -> list[int]:
    """Generate a degree sequence from the supplied degree counts."""

    degree_sequence: list[int] = []

    # Expand each degree count into individual node degrees.
    for index in range(0, len(degree_counts)):

        current_degree: int = index + policy.min_node_degree

        for _ in range(0, degree_counts[index]):
            degree_sequence.append(current_degree)

    return degree_sequence


# -- GENERATE TOPOLOGY STATE --------=======----------------------------------------------------------------------------
def generate_topology_state(
    state: State,
    degree_sequence: list[int]
) -> None:
    """Construct a graph using a minimum-degree-first Havel-Hakimi variation."""

    # Create one node for every degree in the sequence.
    for _ in range(0, len(degree_sequence)):
        add_node(state)

    # Copy the degree sequence so remaining degrees can be modified.
    remaining_degrees: list[int] = degree_sequence.copy()

    # Continue generating connections until all remaining degrees are zero.
    while True:

        # Initialize the minimum index as invalid.
        minimum_index: int = -1

        # Search for the smallest positive remaining degree.
        for index in range(0, len(remaining_degrees)):

            # Skip nodes that have no remaining connections.
            if remaining_degrees[index] == 0:
                continue

            # Select the first eligible node or a node with a smaller degree.
            if minimum_index == -1 or remaining_degrees[index] < remaining_degrees[minimum_index]:
                minimum_index = index

        # Stop when all remaining degrees have been satisfied.
        if minimum_index == -1:
            break

        # Store the number of connections required by the selected node.
        minimum_degree: int = remaining_degrees[minimum_index]

        # Store the neighbor indices selected for the current anchor.
        anchor_indices: list[int] = []

        # Select one distinct neighbor for each required connection.
        for _ in range(0, minimum_degree):

            # Initialize the maximum index as invalid.
            maximum_index: int = -1

            # Search backward for the highest eligible remaining degree.
            for index in range(len(remaining_degrees) - 1, -1, -1):

                # Skip completed nodes and previously selected neighbors.
                if remaining_degrees[index] == 0 or index in anchor_indices:
                    continue

                # Select the first eligible node or a node with a larger degree.
                if maximum_index == -1 or remaining_degrees[index] > remaining_degrees[maximum_index]:
                    maximum_index = index

            # Record the selected neighbor to prevent duplicate connections.
            anchor_indices.append(maximum_index)

        # Connect the minimum node to each selected maximum node.
        for maximum_index in anchor_indices:
            add_edge(state, minimum_index, maximum_index)

            # Decrement the remaining degrees of both connected nodes.
            remaining_degrees[minimum_index] -= 1
            remaining_degrees[maximum_index] -= 1


# -- ADD NODE ----------------------------------------------------------------------------------------------------------
def add_node(
    state: State
) -> int:
    """Add a node to the topology and return its unique identifier."""

    # Retrieve the next available node identifier.
    node_id_to_add: int = state.next_node_id

    # Add a new node to the topology map.
    state.topology_map[node_id_to_add] = Node()

    # Increment the next available node identifier.
    state.next_node_id += 1

    return node_id_to_add


# -- ADD EDGE ---------------------------------------------------------------------------------------------------------
def add_edge(
    state: State,
    first_node_id: int,
    second_node_id: int
) -> None:
    """Add an undirected edge between two existing topology nodes."""

    # Add the second node to the first node's adjacency list.
    state.topology_map[first_node_id].adjacent_node_ids.append(second_node_id)

    # Add the first node to the second node's adjacency list.
    state.topology_map[second_node_id].adjacent_node_ids.append(first_node_id)
