from topology import library
from exporters import graphviz
from topology.policy import Policy
from topology.state import State
from utils.random_stream import RandomStream
from pathlib import Path
from desktop.application import Application


# Initialize the desktop application.
application = Application()
application.create_layout()
application.create_header()
application.create_policy_controls()
application.run()

"""
# Initialize the topology policy, state, and deterministic random stream.
policy = Policy()
state = State()
random_stream = RandomStream(12345)

# Generate the topology.
library.generate_topology(policy, state, random_stream)

# Define the output directory and create it if necessary.
output_directory = Path("output")
output_directory.mkdir(exist_ok=True)

# Define the output file paths.
dot_file_path = output_directory / "topology.dot"
svg_file_path = output_directory / "topology.svg"

# Export the topology to a DOT file.
graphviz.export_topology_dot(state, dot_file_path)

# Convert the DOT file into an SVG visualization.
graphviz.convert_dot_to_svg(dot_file_path, svg_file_path)

# Open the generated SVG visualization.
graphviz.open_svg(svg_file_path)
"""