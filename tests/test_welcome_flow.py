from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from check_welcome_flow import first_difference


class WelcomeComparison(unittest.TestCase):
    def test_observe_structure_without_printing_values(self):
        def tree(*children, tag='input', **attributes):
            return dict(tag=tag, children=list(children), attributes=attributes)

        self.assertIsNone(first_difference(tree('hello'), tree('hello')))
        for left, right, path in [
            (tree('private'), tree(''), 'children[0].text'),
            (tree('private'), tree(tree()), 'children[0].kind'),
            (tree(tree(value='private')), tree(tree(value='')), 'children[0].attributes.value'),
            (tree(hidden=''), tree(), 'attributes.hidden'),
            (tree(), tree('private'), 'children.length'),
            (tree(tag='div'), tree(), 'tag'),
        ]:
            with self.subTest(path=path):
                self.assertEqual(first_difference(left, right), 'root.' + path)


if __name__ == '__main__':
    unittest.main()
