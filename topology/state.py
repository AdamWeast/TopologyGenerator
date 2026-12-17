"""Define the state of a generated topology."""

from topology.node import Node


class State:
    """Store the nodes and persistent state of a topology."""

    def __init__(self) -> None:
        """Initialize an empty topology state."""

        # Initialize the topology map with node IDs as keys.
        self.topology_map: dict[int, Node] = {}

        # Initialize the identifier assigned to the next created node.
        self.next_node_id: int = 0