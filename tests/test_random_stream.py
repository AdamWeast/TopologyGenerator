"""Provide unit tests for the deterministic random stream."""

from unittest import TestCase
from utils.random_stream import RandomStream


class TestRandomStream(TestCase):
    """Test the functionality and reliability of RandomStream."""

    def test_seed_initialization(self) -> None:
        """Verify that a valid initial seed is stored correctly."""

        # Arrange
        initial_seed = 12345

        # Act
        random_stream = RandomStream(initial_seed)

        # Assert
        self.assertEqual(random_stream.current_seed, initial_seed)

    def test_seed_masking(self) -> None:
        """Verify that oversized seeds are restricted to 64 bits."""

        # Arrange
        initial_seed = RandomStream.UINT64_MASK + 1
        expected_seed = 0

        # Act
        random_stream = RandomStream(initial_seed)

        # Assert
        self.assertEqual(random_stream.current_seed, expected_seed)

    def test_known_output(self) -> None:
        """Verify that a known seed produces the expected output."""

        # Arrange
        test_cases = [
            (0, 16294208416658607535),
            (1, 10451216379200822465),
            (18446744073709551615, 16490336266968443936)
        ]

        # Act
        for initial_seed, expected_result in test_cases:

            result = RandomStream(initial_seed).get_unsigned_int64()

            # Assert
            self.assertEqual(result, expected_result)

    def test_state_advancement(self) -> None:
        """Verify that the internal state advances correctly between calls."""

        # Arrange
        initial_seed = 12345
        increment = 0x9E3779B97F4A7C15
        expected_seed = (initial_seed + increment) & RandomStream.UINT64_MASK

        # Act
        random_stream = RandomStream(initial_seed)
        random_stream.get_unsigned_int64()

        # Assert
        self.assertEqual(random_stream.current_seed, expected_seed)

    def test_state_wraparound(self) -> None:
        """Verify that the internal state wraps at the 64-bit boundary."""

        # Arrange
        initial_seed = RandomStream.UINT64_MASK
        increment = 0x9E3779B97F4A7C15
        expected_seed = increment - 1

        # Act
        random_stream = RandomStream(initial_seed)
        random_stream.get_unsigned_int64()

        # Assert
        self.assertEqual(random_stream.current_seed, expected_seed)

    def test_deterministic_sequence(self) -> None:
        """Verify that identical seeds produce identical sequences."""

        # Arrange
        first_seed = 12345
        second_seed = 12345

        random_stream_first = RandomStream(first_seed)
        random_stream_second = RandomStream(second_seed)

        # Act
        for _ in range(100):

            result_first = random_stream_first.get_unsigned_int64()
            result_second = random_stream_second.get_unsigned_int64()

            # Assert
            self.assertEqual(result_first, result_second)