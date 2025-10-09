import unittest

from textnode import TextNode, TextType, text_to_textnodes, split_nodes_delimiter, split_nodes_image, split_nodes_link, extract_markdown_images, extract_markdown_links
from utilities import extract_title

class TestExactingIMGAndLINK(unittest.TestCase):
    def test_extract_markdown_images(self):
      matches = extract_markdown_images(
          "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
      )
      self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://google.dev) and [another link](https://blog.google.dev)"
        )
        self.assertListEqual(
            [
                ("link", "https://google.dev"),
                ("another link", "https://blog.google.dev"),
            ],
            matches,
        )

class TestSplitNodesDelimiter(unittest.TestCase):
    def test_split_nodes_delimiter_basic(self):
        node = TextNode("Hello *world* today", TextType.TEXT)
        nodes = split_nodes_delimiter([node], "*", TextType.BOLD)
        self.assertEqual(
            nodes,
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
                TextNode(" today", TextType.TEXT),
            ]
        )

    def test_split_nodes_delimiter_missing_pair(self):
        node = TextNode("Hello *world today", TextType.TEXT)
        with self.assertRaises(ValueError) as context:
            split_nodes_delimiter([node], "*", TextType.BOLD)
        self.assertTrue("missing closing delimiter" in str(context.exception))

    def test_split_nodes_delimiter_multiple_pairs(self):
        node = TextNode("*one* normal *two* end", TextType.TEXT)
        nodes = split_nodes_delimiter([node], "*", TextType.BOLD)
        self.assertEqual(
            nodes,
            [
                TextNode("one", TextType.BOLD),
                TextNode(" normal ", TextType.TEXT),
                TextNode("two", TextType.BOLD),
                TextNode(" end", TextType.TEXT),
            ]
        )
    
    def test_split_nodes_delimiter_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ]
        )

class TestSplitNodesLinkAndImage(unittest.TestCase):
    def test_split_images_basic(self):
        # Test basic image splitting
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMG, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMG, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_images_empty_list(self):
        # Test error on empty list
        with self.assertRaises(ValueError) as context:
            split_nodes_image([])
        self.assertTrue("Empty List!" in str(context.exception))

    def test_split_links_basic(self):
        # Test basic link splitting
        node = TextNode(
            "This is text with a [link](https://boot.dev) and [another](https://blog.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("another", TextType.LINK, "https://blog.boot.dev"),
            ],
            new_nodes,
        )

    def test_split_links_no_links(self):
        # Test text without any links
        node = TextNode("This is just plain text", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([node], new_nodes)

    def test_split_links_multiple_nodes(self):
        # Test processing multiple nodes
        nodes = [
            TextNode("Start [link1](url1) middle", TextType.TEXT),
            TextNode("No links here", TextType.TEXT),
            TextNode("End [link2](url2) text", TextType.TEXT),
        ]
        new_nodes = split_nodes_link(nodes)
        self.assertListEqual(
            [
                TextNode("Start ", TextType.TEXT),
                TextNode("link1", TextType.LINK, "url1"),
                TextNode(" middle", TextType.TEXT),
                TextNode("No links here", TextType.TEXT),
                TextNode("End ", TextType.TEXT),
                TextNode("link2", TextType.LINK, "url2"),
                TextNode(" text", TextType.TEXT),
            ],
            new_nodes,
        )

class TestSplitTextToNodes(unittest.TestCase):
    def test_text_to_textnodes(self):
        nodes = text_to_textnodes(
            "This is **text** with an _italic_ word and a `code block` and an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://boot.dev)"
        )
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("image", TextType.IMG, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            nodes,
        )

    def test_extract_title(self):
        self.assertEqual(extract_title('# Hello'), 'Hello')

if __name__ == "__main__":
    unittest.main()