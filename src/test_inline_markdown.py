import unittest

from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link
from textnode import TextNode, TextType

class TestSplitNodesDelimiter(unittest.TestCase):
    def test_basic_code_split(self):
        node = TextNode("some text with `special` inside", TextType.TEXT)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        expected = [
            TextNode("some text with ", TextType.TEXT),
            TextNode("special", TextType.CODE),
            TextNode(" inside", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_basic_bold_split(self):
        node = TextNode("some text with **special** inside", TextType.TEXT)

        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        expected = [
            TextNode("some text with ", TextType.TEXT),
            TextNode("special", TextType.BOLD),
            TextNode(" inside", TextType.TEXT), 
        ]

        self.assertEqual(result, expected)

    def test_basic_italic_split(self):
        node = TextNode("some text with _special_ inside", TextType.TEXT)

        result = split_nodes_delimiter([node], "_", TextType.ITALIC)
    
        expected = [
            TextNode("some text with ", TextType.TEXT),
            TextNode("special", TextType.ITALIC),
            TextNode(" inside", TextType.TEXT), 
        ]

        self.assertEqual(result, expected)

    def test_unmatched_delimiters(self):
        node = TextNode("some text with _special inside", TextType.TEXT)

        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "_", TextType.ITALIC)

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://www.boot.dev)"
        )
        self.assertListEqual([("link", "https://www.boot.dev")], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and another [second link](https://www.youtube.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "https://www.youtube.com"),
            ],
            new_nodes,
        )

if __name__ == "__main__":
    unittest.main()
