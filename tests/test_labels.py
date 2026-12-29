from io import BytesIO
import unittest
from xml.etree import ElementTree

import matplotlib

import ternary


class LabelTests(unittest.TestCase):
    def test_first_figure_save_contains_axis_and_corner_labels(self):
        fig, tax = ternary.figure()
        self.addCleanup(tax.close)
        tax.left_axis_label("old label")
        setters = (tax.left_axis_label, tax.right_axis_label,
                   tax.bottom_axis_label, tax.left_corner_label,
                   tax.right_corner_label, tax.top_corner_label)
        labels = [setter.__name__ for setter in setters]
        for setter, label in zip(setters, labels):
            setter(label)

        with matplotlib.rc_context({"svg.fonttype": "none"}):
            for _ in range(2):
                out = BytesIO()
                fig.savefig(out, format="svg")
                root = ElementTree.fromstring(out.getvalue())
                texts = [node.text for node in root.iter(
                    "{http://www.w3.org/2000/svg}text")]
                self.assertNotIn("old label", texts)
                for label in labels:
                    self.assertEqual(texts.count(label), 1, label)
