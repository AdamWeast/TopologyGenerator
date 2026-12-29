"""Define the configuration parameters for topology generation."""


class Policy:
    """Store the configuration and constraints for topology generation."""

    def __init__(self) -> None:
        """Initialize the topology policy with default parameters."""

        # Initialize the topology generation seed.
        self.topology_seed: int = 0

        # Define the supported node degree range.
        self.min_node_degree: int = 2
        self.max_node_degree: int = 6

        # Define the minimum percentage allocated to each degree category.
        self.min_degree_percentage: int = 5

        # Define the supported node count range.S
        self.min_node_count: int = 50
        self.max_node_count: int = 250

        # Initialize the target node count.
        self.target_node_count: int = 50

        # Initialize an empty list to store the generated degree percentages.
        self.node_degree_percentages: list[int] = []