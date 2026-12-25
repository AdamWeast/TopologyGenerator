from topology.state import State
from pathlib import Path
import subprocess
import webbrowser

# -- EXPORT TOPOLOGY DOT -----------------------------------------------------------------------------------------------
def export_topology_dot(
    state: State,
    file_path: Path
) -> None:
    """Export the topology state to a Graphviz DOT file."""

    # Format the topology graph into Graphviz DOT format.
    dot_output: str = format_topology_dot(state)

    # Write the formatted topology graph to the DOT file.
    file_path.write_text(dot_output, encoding="utf-8")


# -- CONVERT DOT TO SVG ------------------------------------------------------------------------------------------------
def convert_dot_to_svg(
    dot_file_path: Path,
    svg_file_path: Path
) -> None:
    """Convert a Graphviz DOT file into an SVG visualization."""

    # Construct the Graphviz command and its arguments.
    command: list[str] = [
        "dot",
        "-Tsvg",
        str(dot_file_path),
        "-o",
        str(svg_file_path)
    ]

    # Execute Graphviz and verify that the conversion succeeds.
    subprocess.run(command, check=True)


# -- OPEN SVG ---------------------------------------------------------------------------------------------------------
def open_svg(
    svg_file_path: Path
) -> None:
    """Open the generated SVG visualization in the default web browser."""

    # Open the SVG file using its absolute file URI.
    webbrowser.open(svg_file_path.resolve().as_uri())


# -- FORMAT TOPOLOGY DOT -----------------------------------------------------------------------------------------------
def format_topology_dot(
        state: State,
) -> str:
    """Export the topology state to a Graphviz DOT file."""

    # Create the output string and begin the Graphviz graph.
    dot_output: str = ""

    dot_output += "graph Topology\n"
    dot_output += "{\n"

    # Configure the graph's edge routing.
    dot_output += "splines=ortho;\n"

    # Iterate through each node in the topology.
    for node_id, node in state.topology_map.items():

        # Iterate through each node adjacent to the current node.
        for adjacent_node_id in node.adjacent_node_ids:

            if node_id > adjacent_node_id:

                continue

            # Formats the edge between the current and adjacent nodes.
            edge_output: str = f"{node_id} -- {adjacent_node_id};\n"

            # Appends the formatted edge to the graph output.
            dot_output += edge_output

    # Closes the Graphviz graph.
    dot_output += str("}\n")

    return dot_output



