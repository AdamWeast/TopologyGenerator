"""Provide deterministic pseudorandom number generation using SplitMix64."""


class RandomStream:
    """Generate deterministic pseudorandom numbers using SplitMix64."""

    # Retain the lowest 64 bits to simulate unsigned 64-bit arithmetic.
    UINT64_MASK = 0xFFFFFFFFFFFFFFFF


    # -- INITIALIZATION ------------------------------------------------------------------------------------------------
    def __init__(self, initial_seed: int) -> None:
        """Initialize the random stream with the supplied seed."""
        self.current_seed = initial_seed & self.UINT64_MASK


    # -- GET UNSIGNED INT64 --------------------------------------------------------------------------------------------
    def get_unsigned_int64(self) -> int:
        """Generate the next unsigned 64-bit pseudorandom integer."""

        # Advance the internal state and enforce 64-bit wraparound.
        self.current_seed += 0x9E3779B97F4A7C15
        self.current_seed &= self.UINT64_MASK

        # Copy the seed before performing the mixing operations.
        result = self.current_seed

        # Perform the first mixing operation and discard excess bits.
        result = (result ^ (result >> 30)) * 0xBF58476D1CE4E5B9
        result &= self.UINT64_MASK

        # Perform the second mixing operation and discard excess bits.
        result = (result ^ (result >> 27)) * 0x94D049BB133111EB
        result &= self.UINT64_MASK

        # Complete the final mixing operation.
        result = result ^ (result >> 31)

        return result


    # -- RAND RANGE ----------------------------------------------------------------------------------------------------
    def rand_range(self, minimum: int, maximum: int) -> int:
        """Generate an unbiased random integer within an inclusive range."""

        # Ensure the minimum does not exceed the maximum.
        if minimum > maximum:
            raise ValueError("Minimum cannot exceed maximum.")

        # Calculate the number of possible outcomes in the inclusive range.
        range_size = maximum - minimum + 1

        # Ensure the requested range does not exceed the generator's capacity.
        if range_size > self.UINT64_MASK + 1:
            raise ValueError("Range size cannot exceed 2^64.")

        # Calculate the rejection threshold to eliminate modulo bias.
        threshold = (self.UINT64_MASK + 1) % range_size

        # Generate the initial unsign ed 64-bit pseudorandom integer.
        random_value = self.get_unsigned_int64()

        # Reject values that fall outside the unbiased interval.
        while random_value < threshold:
            random_value = self.get_unsigned_int64()

        # Map the accepted random value into the requested range.
        result = minimum + (random_value % range_size)

        return result