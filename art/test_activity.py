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
                        path, hits, steps = course(grid,wrap)
                        self.assertEqual(sum(a[2] != b[2] for a,b in zip(path,path[1:])),
                                         int(wrap < len(grid)))
                        self.assertEqual(steps, sum(abs(x-xx)+abs(y-yy)
                                                   for (x,y,i),(xx,yy,j) in zip(path,path[1:]) if i==j))
                        for col,week in enumerate(grid):
                            panel, slot = divmod(col,wrap)
                            for row,(_,n,_) in week.items():
                                if n:
                                    self.assertTrue(0 < hits[(slot,row,panel)] < steps)

    def test_incomplete_data(self):
        with self.assertRaises(ValueError):
            _Calendar().rows()


if __name__=='__main__':
    unittest.main()
