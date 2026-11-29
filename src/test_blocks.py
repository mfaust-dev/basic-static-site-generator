import unittest

from blocks import markdown_to_blocks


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


if __name__ == '__main__':
    unittest.main()
