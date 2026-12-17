from topology import library
from topology.policy import Policy
from utils.random_stream import RandomStream


# Initialize the topology policy.
policy = Policy()

# Initialize the deterministic random stream.
random_stream = RandomStream(12345)

# Display the first pseudorandom integer without advancing the generation stream.
print("Pseudorandom integer:", random_stream.get_unsigned_int64())

# Generate the degree percentages.
library.generate_degree_percentages(policy, random_stream)

# Display the generated degree percentages.
print("Degree percentages:", policy.node_degree_percentages)