"""Offline regression checks for the calendar, including partial weeks on phones."""
from datetime import date, timedelta
from math import ceil
import unittest

from arcade import course, weeks
from data import _Calendar


class CalendarTests(unittest.TestCase):
    def test_routes(self):
        for length in (365,366,370,371):
            for weekday in range(7):
                start = date(2026,1,4) + timedelta(days=weekday)
                for interval in (1,8,17,300):
                    days = [((start+timedelta(days=i)).isoformat(),int(i%interval==0),int(i%interval==0))
                            for i in range(length)]
                    grid = weeks(days)
                    for wrap in (len(grid),ceil(len(grid)/2)):
                        path, hits, steps, distances = course(grid,wrap)
                        for values in (steps,distances):
                            self.assertEqual(len(path),len(values))
                            self.assertTrue(all(a < b for a,b in zip(values, values[1:])))
                        for col,week in enumerate(grid):
                            panel, slot = divmod(col,wrap)
                            for row,(_,n,_) in week.items():
                                if n:
                                    self.assertTrue(0 < hits[(slot,row,panel)] < steps[-1])

    def test_incomplete_data(self):
        with self.assertRaises(ValueError):
            _Calendar().rows()


if __name__=='__main__':
    unittest.main()
