"""Provide unit tests for the deterministic random stream."""

from unittest import TestCase

from utils.random_stream import RandomStream


class TestRandomStream(TestCase):
    """Test the functionality and reliability of RandomStream."""

    # -- TEST INITIALIZATION -------------------------------------------------------------------------------------------

    def test_init_seed_masking(self) -> None:
        """Verify that oversized seeds are restricted to 64 bits."""

        initial_seed = RandomStream.UINT64_MASK + 1
        expected_seed = 0

        random_stream = RandomStream(initial_seed)

        # Verify that the initial seed wraps at the 64-bit boundary.
        self.assertEqual(
            random_stream.current_seed,
            expected_seed
        )


    # -- TEST GET UNSIGNED INT64 ---------------------------------------------------------------------------------------

    def test_get_unsigned_int64_state_wraparound(self) -> None:
        """Verify that the internal state wraps at the 64-bit boundary."""

        initial_seed = RandomStream.UINT64_MASK
        increment = 0x9E3779B97F4A7C15
        expected_seed = increment - 1

        random_stream = RandomStream(initial_seed)
        random_stream.get_unsigned_int64()

        # Verify that advancing the internal state wraps correctly.
        self.assertEqual(
            random_stream.current_seed,
            expected_seed
        )

    def test_get_unsigned_int64_known_sequence(self) -> None:
        """Verify that outputs match the SplitMix64 reference sequence."""

        random_stream = RandomStream(12345)

        expected_values = [
            0x22118258A9D111A0,
            0x346EDCE5F713F8ED,
            0x1E9A57BC80E6721D
        ]

        # Verify each generated value against the reference sequence.
        for expected_value in expected_values:
            result = random_stream.get_unsigned_int64()

            self.assertEqual(
                result,
                expected_value
            )

    def test_get_unsigned_int64_deterministic_sequence(self) -> None:
        """Verify that identical seeds produce identical sequences."""

        random_stream_first = RandomStream(12345)
        random_stream_second = RandomStream(12345)

        # Verify that both streams generate matching sequences.
        for _ in range(1000):
            result_first = random_stream_first.get_unsigned_int64()
            result_second = random_stream_second.get_unsigned_int64()

            self.assertEqual(
                result_first,
                result_second
            )


    # -- TEST RAND RANGE -----------------------------------------------------------------------------------------------

    def test_rand_range_bounds(self) -> None:
        """Verify that outputs remain within the requested bounds."""

        random_stream = RandomStream(12345)

        test_cases = [
            (50, 250),
            (0, 100),
            (-10, 10),
            (-20, -10)
        ]

        # Verify that each generated value satisfies its requested bounds.
        for _ in range(10000):
            for minimum, maximum in test_cases:
                result = random_stream.rand_range(minimum, maximum)

                self.assertGreaterEqual(
                    result,
                    minimum
                )

                self.assertLessEqual(
                    result,
                    maximum
                )

    def test_rand_range_inclusive_endpoints(self) -> None:
        """Verify that both endpoints of a range can be generated."""

        random_stream = RandomStream(12345)
        minimum = 0
        maximum = 3

        found_minimum = False
        found_maximum = False

        for _ in range(1000):
            result = random_stream.rand_range(minimum, maximum)

            if result == minimum:
                found_minimum = True

            if result == maximum:
                found_maximum = True

        # Verify that both endpoints were generated.
        self.assertTrue(
            found_minimum
        )

        self.assertTrue(
            found_maximum
        )

    def test_rand_range_equal_bounds(self) -> None:
        """Verify that identical bounds return the specified value."""

        random_stream = RandomStream(12345)

        test_cases = [
            100,
            0,
            -2147483648,
            2147483647
        ]

        # Verify that equal bounds return the only possible value.
        for expected_value in test_cases:
            result = random_stream.rand_range(
                expected_value,
                expected_value
            )

            self.assertEqual(
                result,
                expected_value
            )

    def test_rand_range_full_signed_int32_range(self) -> None:
        """Verify that the full signed 32-bit range maps correctly."""

        random_stream = RandomStream(12345)
        reference_stream = RandomStream(12345)

        minimum = -2147483648
        maximum = 2147483647

        # Verify generated values against the expected signed mapping.
        for _ in range(1000):
            raw_value = reference_stream.get_unsigned_int64()
            expected_result = minimum + (raw_value % 4294967296)

            result = random_stream.rand_range(minimum, maximum)

            self.assertEqual(
                result,
                expected_result
            )

    def test_rand_range_full_unsigned_int64_range(self) -> None:
        """Verify that the full unsigned 64-bit range maps correctly."""

        random_stream = RandomStream(12345)
        reference_stream = RandomStream(12345)

        minimum = 0
        maximum = RandomStream.UINT64_MASK

        # Verify that full-range outputs match the raw unsigned values.
        for _ in range(1000):
            expected_result = reference_stream.get_unsigned_int64()
            result = random_stream.rand_range(minimum, maximum)

            self.assertEqual(
                result,
                expected_result
            )

    def test_rand_range_mixed_generation_determinism(self) -> None:
        """Verify that mixed generation calls remain reproducible."""

        random_stream_first = RandomStream(12345)
        random_stream_second = RandomStream(12345)

        first_unsigned_a = random_stream_first.get_unsigned_int64()
        node_count_a = random_stream_first.rand_range(50, 250)
        percentage_a = random_stream_first.rand_range(0, 100)
        second_unsigned_a = random_stream_first.get_unsigned_int64()

        first_unsigned_b = random_stream_second.get_unsigned_int64()
        node_count_b = random_stream_second.rand_range(50, 250)
        percentage_b = random_stream_second.rand_range(0, 100)
        second_unsigned_b = random_stream_second.get_unsigned_int64()

        # Verify that mixed generation calls produce matching results.
        self.assertEqual(
            first_unsigned_a,
            first_unsigned_b
        )

        self.assertEqual(
            node_count_a,
            node_count_b
        )

        self.assertEqual(
            percentage_a,
            percentage_b
        )

        self.assertEqual(
            second_unsigned_a,
            second_unsigned_b
        )