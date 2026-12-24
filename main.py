from topology import library
from topology.policy import Policy
from topology.state import State
from utils.random_stream import RandomStream


# Initialize the topology policy.
policy = Policy()

# Initialize the topology state.
state = State()

# Initialize the deterministic random stream.
random_stream = RandomStream(12345)

library.generate_topology(
    policy,
    state,
    random_stream
)

# Display the target node count.
print("Target Node Count:", policy.target_node_count)

# Display the generated degree percentages.
print("Degree percentages:", policy.node_degree_percentages)

# Display the generate topology state.
for node_id in state.topology_map:
    print(node_id, state.topology_map[node_id].adjacent_node_ids)

