import unittest

import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from numpy.testing import assert_array_almost_equal

from ternary.heatmapping import background_color


class BackgroundColorTest(unittest.TestCase):

    def test_background_preserves_scatter_cycle(self):
        fig, ax = plt.subplots()
        self.addCleanup(plt.close, fig)
        ax.set_prop_cycle(color=['red', 'green', 'blue'])

        for expected in ['red', 'green']:
            patch, = background_color(ax, 'whitesmoke', 1, alpha=0.75)
            points = ax.scatter([0.5], [0.1])
            assert_array_almost_equal(points.get_facecolor()[0], to_rgba(expected))
            assert_array_almost_equal(patch.get_facecolor(), to_rgba('whitesmoke', 0.75))
            patch.remove()
