"""Provide unit tests for topology generation and manipulation."""

from unittest import TestCase

from topology import library
from topology.policy import Policy
from topology.state import State
from topology.node import Node
from utils.random_stream import RandomStream


class TestTopologyLibrary(TestCase):
    """Test the functionality of topology library functions."""

    # -- TEST GENERATE TOPOLOGY ----------------------------------------------------------------------------------------

    def test_generate_topology(self) -> None:
        """Verify the complete topology generation pipeline."""

        policy = Policy()
        policy.min_node_count = 11
        policy.max_node_count = 20

        state = State()
        random_stream = RandomStream(42)

        expected_degree_sequence: list[int] = [2, 2, 2, 3, 3, 3, 4, 5, 6, 6, 6, 6, 6, 6]

        library.generate_topology(
            policy,
            state,
            random_stream
        )

        actual_degree_sequence: list[int] = []

        for node_id in range(0, len(state.topology_map)):
            actual_degree_sequence.append(len(state.topology_map[node_id].adjacent_node_ids))

        # Verify that the generated topology satisfies the policy node count.
        self.assertEqual(
            len(state.topology_map),
            policy.target_node_count
        )

        # Verify that the completed topology satisfies the expected degree sequence.
        self.assertEqual(
            actual_degree_sequence,
            expected_degree_sequence
        )


    # -- TEST GENERATE TOPOLOGY POLICY ---------------------------------------------------------------------------------

    def test_generate_topology_policy(self) -> None:
        """Verify the output of the topology policy generation pipeline."""

        policy = Policy()
        policy.min_node_count = 11
        policy.max_node_count = 20

        random_stream = RandomStream(42)

        expected_degree_sequence: list[int] = [2, 2, 2, 3, 3, 3, 4, 5, 6, 6, 6, 6, 6, 6]

        degree_sequence = library.generate_topology_policy(
            policy,
            random_stream
        )

        # Verify the generated target node count.
        self.assertEqual(
            policy.target_node_count,
            14
        )

        # Verify the completed degree sequence.
        self.assertEqual(
            degree_sequence,
            expected_degree_sequence
        )


    # -- TEST GENERATE DEGREE PERCENTAGES ------------------------------------------------------------------------------

    def test_generate_degree_percentages(self) -> None:
        """Verify the generated degree percentage distribution."""

        policy = Policy()
        random_stream = RandomStream(12345)

        library.generate_degree_percentages(policy, random_stream)

        # Verify that the percentage count matches the category count.
        degree_category_count = (policy.max_node_degree - policy.min_node_degree + 1)

        self.assertEqual(
            len(policy.node_degree_percentages),
            degree_category_count
        )

        # Verify that each percentage satisfies the configured minimum.
        for percentage in policy.node_degree_percentages:
            self.assertGreaterEqual(
                percentage,
                policy.min_degree_percentage
            )

        # Verify that the generated degree percentages sum to 100.
        total_percentage = 0

        for percentage in policy.node_degree_percentages:
            total_percentage += percentage

        self.assertEqual(
            total_percentage,
            100
        )


    # -- TEST GENERATE DEGREE COUNTS -----------------------------------------------------------------------------------

    def test_generate_degree_counts(self) -> None:
        """Verify the generated node counts across degree categories."""

        policy = Policy()
        policy.target_node_count = 53
        policy.node_degree_percentages = [27, 8, 21, 7, 37]

        degree_counts: list[int] = []

        library.generate_degree_counts(policy, degree_counts)

        # Verify that the degree count matches the category count.
        self.assertEqual(
            len(degree_counts),
            len(policy.node_degree_percentages)
        )

        # Verify that remaining nodes are distributed correctly.
        expected_degree_counts: list[int] = [14, 4, 11, 4, 20]

        self.assertEqual(
            degree_counts,
            expected_degree_counts
        )

        # Verify that the total assigned nodes match the target node count.
        total_node_count = 0

        for node_count in degree_counts:
            total_node_count += node_count

        self.assertEqual(
            total_node_count,
            policy.target_node_count
        )


    # -- TEST RESOLVE DEGREE SUM PARITY --------------------------------------------------------------------------------

    def test_resolve_degree_sum_parity(self) -> None:
        """Verify parity correction while minimizing distribution deviation."""

        policy = Policy()
        policy.target_node_count = 23
        policy.node_degree_percentages = [10, 20, 30, 25, 15]

        # Verify an even degree sum requires no modification.
        even_degree_counts: list[int] = [2, 5, 7, 5, 4]
        expected_even_degree_counts = even_degree_counts.copy()

        library.resolve_degree_sum_parity(policy, even_degree_counts)

        self.assertEqual(
            even_degree_counts,
            expected_even_degree_counts
        )

        # Verify an odd degree sum is corrected with minimum deviation.
        odd_degree_counts: list[int] = [2, 5, 7, 6, 3]
        expected_odd_degree_counts: list[int] = [2, 4, 7, 6, 4]

        library.resolve_degree_sum_parity(policy, odd_degree_counts)

        self.assertEqual(
            odd_degree_counts,
            expected_odd_degree_counts
        )


    # -- TEST GENERATE DEGREE SEQUENCE ---------------------------------------------------------------------------------

    def test_generate_degree_sequence(self) -> None:
        """Verify the expansion of degree counts into a degree sequence."""

        policy = Policy()
        policy.min_node_degree = 2

        degree_counts: list[int] = [2, 0, 3, 2, 1]
        expected_degree_counts: list[int] = degree_counts.copy()
        expected_degree_sequence: list[int] = [2, 2, 4, 4, 4, 5, 5, 6]

        degree_sequence = library.generate_degree_sequence(
            policy,
            degree_counts
        )

        # Verify the number of generated degrees.
        self.assertEqual(
            len(degree_sequence),
            8
        )

        # Verify the expansion and ordering of each degree category.
        self.assertEqual(
            degree_sequence,
            expected_degree_sequence
        )

        # Verify that the supplied degree counts remain unchanged.
        self.assertEqual(
            degree_counts,
            expected_degree_counts
        )


    # -- TEST GENERATE TOPOLOGY STATE ----------------------------------------------------------------------------------

    def test_generate_topology_state(self) -> None:
        """Verify the construction of a graph from a degree sequence."""

        state = State()
        expected_degree_sequence: list[int] = [2, 2, 2, 3, 3]
        degree_sequence: list[int] = expected_degree_sequence.copy()

        library.generate_topology_state(state, degree_sequence)

        # Verify the number of generated nodes.
        self.assertEqual(
            len(state.topology_map),
            len(expected_degree_sequence)
        )

        # Verify that the original degree sequence remains unchanged.
        self.assertEqual(
            degree_sequence,
            expected_degree_sequence
        )

        # Verify that each node satisfies its required degree.
        for node_id in range(0, len(expected_degree_sequence)):
            self.assertEqual(
                len(state.topology_map[node_id].adjacent_node_ids),
                expected_degree_sequence[node_id]
            )

        # Verify that all connections are valid, bidirectional, and unique.
        for node_id in state.topology_map:
            adjacent_node_ids = state.topology_map[node_id].adjacent_node_ids

            for adjacent_node_id in adjacent_node_ids:
                self.assertIn(
                    adjacent_node_id,
                    state.topology_map
                )

                self.assertIn(
                    node_id,
                    state.topology_map[adjacent_node_id].adjacent_node_ids
                )

                self.assertNotEqual(
                    node_id,
                    adjacent_node_id
                )

                self.assertEqual(
                    adjacent_node_ids.count(adjacent_node_id),
                    1
                )


    # -- TEST ADD NODE -------------------------------------------------------------------------------------------------

    def test_add_node(self) -> None:
        """Verify node creation and unique identifier assignment."""

        state = State()

        first_node_id = library.add_node(state)
        second_node_id = library.add_node(state)

        # Verify that the generated identifiers are correct.
        self.assertEqual(
            first_node_id,
            0
        )

        self.assertEqual(
            second_node_id,
            1
        )

        # Verify that both nodes exist in the topology map.
        self.assertEqual(
            len(state.topology_map),
            2
        )

        self.assertIsInstance(
            state.topology_map[first_node_id],
            Node
        )

        self.assertIsInstance(
            state.topology_map[second_node_id],
            Node
        )

        # Verify that both nodes have empty, independent adjacency lists.
        self.assertEqual(
            state.topology_map[first_node_id].adjacent_node_ids,
            []
        )

        self.assertEqual(
            state.topology_map[second_node_id].adjacent_node_ids,
            []
        )

        self.assertIsNot(
            state.topology_map[first_node_id].adjacent_node_ids,
            state.topology_map[second_node_id].adjacent_node_ids
        )

        # Verify that the next available node identifier has advanced.
        self.assertEqual(
            state.next_node_id,
            2
        )


    # -- TEST ADD EDGE -------------------------------------------------------------------------------------------------

    def test_add_edge(self) -> None:
        """Verify the creation and preservation of undirected connections."""

        state = State()

        first_node_id = library.add_node(state)
        second_node_id = library.add_node(state)
        third_node_id = library.add_node(state)

        library.add_edge(state, first_node_id, second_node_id)
        library.add_edge(state, first_node_id, third_node_id)

        # Verify that all connections are bidirectional and preserved.
        self.assertEqual(
            state.topology_map[first_node_id].adjacent_node_ids,
            [second_node_id, third_node_id]
        )

        self.assertEqual(
            state.topology_map[second_node_id].adjacent_node_ids,
            [first_node_id]
        )

        self.assertEqual(
            state.topology_map[third_node_id].adjacent_node_ids,
            [first_node_id]
        )