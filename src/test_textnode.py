import unittest

from textnode import *


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("This is anchor text", TextType.LINK, "https://www.google.com")
        node2 = TextNode("This is anchor text", TextType.LINK, "https://www.google.com")
        self.assertEqual(node, node2)

    def test_unequal_texttype(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node")

    def test_italic(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node")

    def test_code(self):
        node = TextNode("This is a text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a text node")

    def test_link(self):
        node = TextNode("This is a text node", TextType.LINK, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a text node")
        self.assertEqual(html_node.props, {"href": "https://www.google.com"})

    def test_image(self):
        node = TextNode(
            "This is a text node",
            TextType.IMAGE,
            "https://www.blah.com/image1.jpg"
        )
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(
            html_node.props,
            {"src": "https://www.blah.com/image1.jpg", "alt": "This is a text node"}
        )

    def test_unknown(self):
        node = TextNode("This is a text node", None)
        self.assertRaises(ValueError, text_node_to_html_node, node)

    def test_split_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        expected_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_bold(self):
        node = TextNode("This is text with **bold text** included", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected_nodes = [
            TextNode("This is text with ", TextType.TEXT),
            TextNode("bold text", TextType.BOLD),
            TextNode(" included", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_italic(self):
        node = TextNode("This is text with _italic text_ included", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        expected_nodes = [
            TextNode("This is text with ", TextType.TEXT),
            TextNode("italic text", TextType.ITALIC),
            TextNode(" included", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_on_boundary(self):
        node = TextNode("This is text with **bold text**", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected_nodes = [
            TextNode("This is text with ", TextType.TEXT),
            TextNode("bold text", TextType.BOLD),
            TextNode("", TextType.TEXT)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_unmatched(self):
        node = TextNode("This is text with an **unmatched delimiter", TextType.TEXT)
        self.assertRaises(ValueError, split_nodes_delimiter, [node], "**", TextType.TEXT)

    def test_split_non_text(self):
        node = TextNode("This is not a text node", TextType.CODE)
        new_nodes = split_nodes_delimiter([node], "'", TextType.CODE)
        expected_nodes = [
            TextNode("This is not a text node", TextType.CODE)
        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_extract_image(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev")], matches)

    def test_extract_multiple_images(self):
        matches = extract_markdown_images(
            "This is a text with an ![image](https://i.imgur.com/blah.png) "
            "and an ![alt text](https://i.imgur.com/blah2.png)"
        )
        self.assertListEqual([
            ("image", "https://i.imgur.com/blah.png"),
            ("alt text", "https://i.imgur.com/blah2.png")
        ], matches)

    def test_extract_multiple_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) "
            "and [to google](https://www.google.com)"
        )
        self.assertListEqual([
            ("to boot dev", "https://www.boot.dev"),
            ("to google", "https://www.google.com")
        ], matches)

    def test_extract_no_images(self):
        matches = extract_markdown_links("This is just text.")
        self.assertListEqual([], matches)

    def test_extract_no_links(self):
        matches = extract_markdown_links("This is text with an ![image](https://i.imgur.com/blah.png)")
        self.assertListEqual([], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/blah.png) and another ![image2](https://i.imgur.com/blah2.png)",
            TextType.TEXT
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/blah.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("image2", TextType.IMAGE, "https://i.imgur.com/blah2.png")
            ],
            new_nodes
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a [link1](https://i.imgur.com) and another [link2](https://www.google.com)",
            TextType.TEXT
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link1", TextType.LINK, "https://i.imgur.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("link2", TextType.LINK, "https://www.google.com")
            ],
            new_nodes
        )

    def test_split_no_images(self):
        node = TextNode(
            "This is text with no images",
            TextType.TEXT
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with no images", TextType.TEXT)
            ],
            new_nodes
        )

    def test_split_no_links(self):
        node = TextNode(
            "This is text with no links",
            TextType.TEXT
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with no links", TextType.TEXT)
            ],
            new_nodes
        )

    def test_text_to_textnodes(self):
        text_nodes = text_to_textnodes(
            "This is **text** with an _italic_ word and a `code block` and "
            "an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        )
        expected_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev")
        ]
        self.assertListEqual(text_nodes, expected_nodes)

    def test_text_to_textnodes_with_multiples(self):
        text_nodes = text_to_textnodes(
            "This is **text** with an _italic_ **word** and `code block` _with_"
            " ![image](https://i.imgur.com/blah.png) and [link1](https://google.com) [link2](https://boot.dev)"
        )
        expected_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" ", TextType.TEXT),
            TextNode("word", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" ", TextType.TEXT),
            TextNode("with", TextType.ITALIC),
            TextNode(" ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/blah.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("link1", TextType.LINK, "https://google.com"),
            TextNode(" ", TextType.TEXT),
            TextNode("link2", TextType.LINK, "https://boot.dev")
        ]
        self.assertListEqual(text_nodes, expected_nodes)


if __name__ == '__main__':
    unittest.main()
