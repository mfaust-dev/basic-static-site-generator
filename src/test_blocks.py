import unittest

from blocks import *


class TestBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        expected_blocks = [
            "This is **bolded** paragraph",
            "This is another paragraph with _italic_ text and `code` here\n"
            "This is the same paragraph on a new line",
            "- This is a list\n- with items"
        ]
        self.assertListEqual(blocks, expected_blocks)

    def test_markdown_to_blocks_empty(self):
        md = ""
        blocks = markdown_to_blocks(md)
        expected_blocks = []
        self.assertListEqual(blocks, expected_blocks)

    def test_block_to_block_type_heading1(self):
        block = "### Test Heading"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.HEADING)

    def test_block_to_block_type_heading7(self):
        block = "####### Test Heading"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_block_to_block_type_code(self):
        block = "```\nprint('Hello, world!')```"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.CODE)

    def test_block_to_block_type_not_code(self):
        block = "```\nprint('Hello, world!')"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_block_to_block_type_quote(self):
        block = "> Quote line 1\n> Quote line 2\n> Quote line 3"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.QUOTE)

    def test_block_to_block_type_not_quote(self):
        block = "> Quote line 1\nQuote line 2"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_block_to_block_type_ul(self):
        block = "- item1\n- item2\n- item3"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.UNORDERED_LIST)

    def test_block_to_block_type_not_ul(self):
        block = "- item1\n item2"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_block_to_block_type_ol(self):
        block = "1. item1\n2. item2\n3. item3"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.ORDERED_LIST)

    def test_block_to_block_type_ol_order(self):
        block = "1. item1\n1. item2"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_block_to_block_type_ol_form(self):
        block = "1. item1\n item2"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_block_to_block_type_paragraph(self):
        block = "This is just text."
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>"
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** "
            "even with inline stuff\n</code></pre></div>"
        )

    def test_heading(self):
        md = """
## Heading _text_
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>Heading <i>text</i></h2></div>"
        )

    def test_blockquote(self):
        md = """
> Quote line 1
> Quote line 2
> Quote line 3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>Quote line 1\nQuote line 2\nQuote line 3</blockquote></div>"
        )

    def test_ul(self):
        md = """
- Item1
- Item2
- Item3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>Item1</li><li>Item2</li><li>Item3</li></ul></div>"
        )

    def test_ol(self):
        md = """
1. Item1
2. Item2
3. Item3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>Item1</li><li>Item2</li><li>Item3</li></ol></div>"
        )

    def test_ol_bold_formatted_items(self):
        md = """
1. **Item1**
2. Item2
3. _Item3_
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li><b>Item1</b></li><li>Item2</li><li><i>Item3</i></li>"
            "</ol></div>"
        )


if __name__ == '__main__':
    unittest.main()
