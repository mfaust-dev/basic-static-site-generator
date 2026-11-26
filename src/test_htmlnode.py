import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_eq_no_child_or_props(self):
        node = HTMLNode("p", "Example paragraph.")
        node2 = HTMLNode("p", "Example paragraph.")
        self.assertEqual(f"{node!r}", f"{node2!r}")

    def test_eq_with_child_and_props(self):
        p_node = HTMLNode("p", "Example paragraph.")
        h1_node = HTMLNode("h1", "Example heading")
        div_node = HTMLNode("div", children=[h1_node, p_node], props={"class": "container"})
        div_node2 = HTMLNode("div", children=[h1_node, p_node], props={"class": "container"})
        self.assertEqual(f"{div_node!r}", f"{div_node2!r}")

    def test_not_eq_with_child(self):
        p_node = HTMLNode("p", "Example paragraph.")
        h1_node = HTMLNode("h1", "Example heading")
        h2_node = HTMLNode("h2", "Example heading")
        div_node = HTMLNode("div", children=[h1_node, p_node], props={"class": "container"})
        div_node2 = HTMLNode("div", children=[h2_node, p_node], props={"class": "container"})
        self.assertNotEqual(f"{div_node!r}", f"{div_node2!r}")


if __name__ == '__main__':
    unittest.main()
