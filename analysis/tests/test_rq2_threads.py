import unittest

from analysis.configuration import Configuration
from analysis.rq2_threads import COLUMNS, thread_rows

THREADS = 8


def cell(environment: str, workload: str, threads: int, value: float) -> tuple[Configuration, list[float]]:
    return Configuration(environment, workload, "few", 1, threads), [value] * 3


def values() -> dict[Configuration, list[float]]:
    return dict(
        [
            cell("chrome", "hist-atomic", 1, 12.0),
            cell("chrome", "hist-local", 1, 2.0),
            cell("native", "hist-atomic", 1, 9.0),
            cell("native", "hist-local", 1, 3.0),
            cell("chrome", "hist-atomic", THREADS, 40.0),
            cell("chrome", "hist-local", THREADS, 1.0),
            cell("native", "hist-atomic", THREADS, 20.0),
            cell("native", "hist-local", THREADS, 2.0),
        ]
    )


class Rq2ThreadsTest(unittest.TestCase):
    def test_what_the_threads_add_is_the_effect_over_the_one_thread_effect(self) -> None:
        (row,) = thread_rows(values(), THREADS)
        named = dict(zip(COLUMNS, row))
        self.assertEqual((named["environment"], named["k"], named["threads"]), ("chrome", "1", "8"))
        self.assertAlmostEqual(float(named["effect_one_thread"]), 2.0)
        self.assertAlmostEqual(float(named["effect"]), 4.0)
        self.assertAlmostEqual(float(named["added_by_threads"]), 2.0)
        self.assertAlmostEqual(float(named["low"]), 2.0)

    def test_a_cell_without_its_one_thread_runs_is_left_out(self) -> None:
        incomplete = values()
        del incomplete[Configuration("native", "hist-local", "few", 1, 1)]
        self.assertEqual(thread_rows(incomplete, THREADS), [])


if __name__ == "__main__":
    unittest.main()
