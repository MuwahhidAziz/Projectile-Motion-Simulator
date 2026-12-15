import unittest

import matplotlib
import numpy as np

matplotlib.use("Agg")

import graphs
from engine import Engine, g


class GraphSeriesTests(unittest.TestCase):
    def test_real_series_uses_engine_motion_api(self):
        engine = Engine(m=0.1, v=20, ang=45, h=2, r=0.01)
        series = graphs._series(engine, real=True)

        self.assertEqual(len(series["t"]), graphs.POINTS)
        np.testing.assert_allclose(
            series["x"],
            [engine.x_real(t) for t in series["t"]],
        )
        np.testing.assert_allclose(
            series["y"],
            [engine.y_real(t) for t in series["t"]],
        )
        np.testing.assert_allclose(
            series["vx"],
            [engine.vx_real(t) for t in series["t"]],
        )
        np.testing.assert_allclose(
            series["vy"],
            [engine.vy_real(t) for t in series["t"]],
        )

        speed = np.hypot(series["vx"], series["vy"])
        np.testing.assert_allclose(series["ax"], -engine.drag * speed * series["vx"])
        np.testing.assert_allclose(
            series["ay"],
            -g - engine.drag * speed * series["vy"],
        )


if __name__ == "__main__":
    unittest.main()
