"""Provide unit tests for topology generation and manipulation."""

from unittest import TestCase

from topology import library
from topology.policy import Policy
from utils.random_stream import RandomStream


class TestTopologyLibrary(TestCase):
    """Test the functionality of topology library functions."""

    # -- TEST GENERATE DEGREE PERCENTAGES ------------------------------------------------------------------------------

    def test_generate_degree_percentages_count(self) -> None:
        """Verify that the percentage count matches the category count."""

        # Arrange
        policy = Policy()
        random_stream = RandomStream(12345)
        degree_category_count = (
            policy.max_node_degree - policy.min_node_degree + 1
        )

        # Act
        library.generate_degree_percentages(policy, random_stream)
        percentage_count = len(policy.node_degree_percentages)

        # Assert
        self.assertEqual(
            percentage_count,
            degree_category_count
        )

    def test_generate_degree_percentages_minimum(self) -> None:
        """Verify that each percentage satisfies the configured minimum."""

        # Arrange
        policy = Policy()
        random_stream = RandomStream(12345)

        # Act
        library.generate_degree_percentages(policy, random_stream)

        for percentage in policy.node_degree_percentages:

            # Assert
            self.assertTrue(
                percentage >= policy.min_degree_percentage
            )

    def test_generate_degree_percentages_sum(self) -> None:
        """Verify that the generated degree percentages sum to 100."""

        # Arrange
        policy = Policy()
        random_stream = RandomStream(12345)
        total_percentage = 0

        # Act
        library.generate_degree_percentages(policy, random_stream)

        for percentage in policy.node_degree_percentages:
            total_percentage += percentage

        # Assert
        self.assertEqual(
            total_percentage,
            100
        )