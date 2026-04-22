import unittest

from textnode import TextNode, TextType
from utils import (
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
)


class TestSplitDelimiter(unittest.TestCase):
    def test_split_code_delimiter(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_split_bold_delimiter(self):
        node = TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded phrase", TextType.BOLD),
                TextNode(" in the middle", TextType.TEXT),
            ],
        )

    def test_split_italic_delimiter(self):
        node = TextNode("This is an _italic_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_split_multiple_delimited_sections(self):
        node = TextNode("This has `first` and `second` code", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This has ", TextType.TEXT),
                TextNode("first", TextType.CODE),
                TextNode(" and ", TextType.TEXT),
                TextNode("second", TextType.CODE),
                TextNode(" code", TextType.TEXT),
            ],
        )

    def test_split_preserves_non_text_nodes(self):
        old_node = TextNode("Already bold", TextType.BOLD)
        new_nodes = split_nodes_delimiter([old_node], "**", TextType.BOLD)
        self.assertEqual(new_nodes, [old_node])

    def test_split_without_delimiter_returns_text_node(self):
        old_node = TextNode("No markdown here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([old_node], "`", TextType.CODE)
        self.assertEqual(new_nodes, [old_node])

    def test_split_missing_closing_delimiter_raises_value_error(self):
        old_node = TextNode("This has `unclosed code", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([old_node], "`", TextType.CODE)


class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_images_multiple(self):
        matches = extract_markdown_images(
            "![rick roll](https://i.imgur.com/aKaOqIh.gif)"
            " and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        self.assertListEqual(
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            matches,
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev")], matches)

    def test_extract_markdown_links_multiple(self):
        matches = extract_markdown_links(
            "[to boot dev](https://www.boot.dev)"
            " and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
            matches,
        )

    def test_extract_markdown_links_ignores_images(self):
        matches = extract_markdown_links(
            "![image](https://i.imgur.com/zjjcJKZ.png)"
            " and [link](https://www.boot.dev)"
        )
        self.assertListEqual([("link", "https://www.boot.dev")], matches)


class TestSplitNodesImage(unittest.TestCase):
    def test_single_image_in_middle(self):
        node = TextNode(
            "This has an ![image](url) in it",
            TextType.TEXT
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This has an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "url"),
                TextNode(" in it", TextType.TEXT),
            ],
            new_nodes
        )

    def test_image_at_beginning(self):
        node = TextNode(
            "![image](url) starts the text",
            TextType.TEXT
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "url"),
                TextNode(" starts the text", TextType.TEXT),
            ],
            new_nodes
        )

    def test_image_at_end(self):
        node = TextNode(
            "Text ends with ![image](url)",
            TextType.TEXT
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("Text ends with ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "url"),
            ],
            new_nodes
        )
    
    def test_split_multiple_images(self):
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

    def test_no_images(self):
        node = TextNode("Just normal text", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [node], 
            new_nodes
        )

    def test_non_text_node(self):
        node = TextNode("A bold statement", TextType.BOLD)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [node], 
            new_nodes
        )
    
    def test_only_image_markdown(self):
        node = TextNode("![image](url)", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [TextNode("image", TextType.IMAGE, "url")], 
            new_nodes
        )

    def test_preserves_existing_image_node(self):
        node = TextNode("image", TextType.IMAGE, "url")
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [node], 
            new_nodes
        )

    def test_multiple_input_nodes(self):
        nodes = [
            TextNode("Before ![image](url)", TextType.TEXT),
            TextNode("Already bold", TextType.BOLD),
            TextNode("After", TextType.TEXT),
        ]
        new_nodes = split_nodes_image(nodes)
        self.assertListEqual(
            [
                TextNode("Before ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "url"),
                TextNode("Already bold", TextType.BOLD),
                TextNode("After", TextType.TEXT)
            ],
            new_nodes
        )


class TestSplitNodesLink(unittest.TestCase):
    def test_single_link_in_middle(self):
        node = TextNode(
            "This has a [link](url) in it",
            TextType.TEXT
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This has a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "url"),
                TextNode(" in it", TextType.TEXT),
            ],
            new_nodes
        )

    def test_link_at_beginning(self):
        node = TextNode(
            "[link](url) starts the text",
            TextType.TEXT
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("link", TextType.LINK, "url"),
                TextNode(" starts the text", TextType.TEXT),
            ],
            new_nodes
        )

    def test_link_at_end(self):
        node = TextNode(
            "Text ends with [link](url)",
            TextType.TEXT
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Text ends with ", TextType.TEXT),
                TextNode("link", TextType.LINK, "url"),
            ],
            new_nodes
        )
    
    def test_split_multiple_links(self):
        node = TextNode(
            "This is text with a [link](https://www.boot.dev) and another [second link](https://www.example.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second link", TextType.LINK, "https://www.example.com"
                ),
            ],
            new_nodes,
        )

    def test_no_links(self):
        node = TextNode("Just normal text", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [node], 
            new_nodes
        )

    def test_non_text_node(self):
        node = TextNode("A bold statement", TextType.BOLD)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [node], 
            new_nodes
        )
    
    def test_only_link_markdown(self):
        node = TextNode("[link](url)", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [TextNode("link", TextType.LINK, "url")], 
            new_nodes
        )

    def test_preserves_existing_link_node(self):
        node = TextNode("link", TextType.LINK, "url")
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [node], 
            new_nodes
        )
    
    def test_multiple_input_nodes(self):
        nodes = [
            TextNode("Before [link](url)", TextType.TEXT),
            TextNode("Already bold", TextType.BOLD),
            TextNode("After", TextType.TEXT),
        ]
        new_nodes = split_nodes_link(nodes)
        self.assertListEqual(
            [
                TextNode("Before ", TextType.TEXT),
                TextNode("link", TextType.LINK, "url"),
                TextNode("Already bold", TextType.BOLD),
                TextNode("After", TextType.TEXT)
            ],
            new_nodes
        )


class TestTextToTextNodes(unittest.TestCase):
    def test_plain_text(self):
        new_nodes = text_to_textnodes("Just a normal sentence.")
        self.assertListEqual(
            [TextNode("Just a normal sentence.", TextType.TEXT)],
            new_nodes,
        )

    def test_text_to_text_node(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        new_nodes = text_to_textnodes(text)
        nodes =[
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertListEqual(
            new_nodes,
            nodes
        )

    def test_multiple_inline_sections(self):
        text = "**bold one** and **bold two** with `code one` and `code two`"
        new_nodes = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("bold one", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("bold two", TextType.BOLD),
                TextNode(" with ", TextType.TEXT),
                TextNode("code one", TextType.CODE),
                TextNode(" and ", TextType.TEXT),
                TextNode("code two", TextType.CODE),
            ],
            new_nodes,
        )

    def test_adjacent_image_and_link(self):
        text = "![alt](image-url)[site](link-url)"
        new_nodes = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("alt", TextType.IMAGE, "image-url"),
                TextNode("site", TextType.LINK, "link-url"),
            ],
            new_nodes,
        )

    def test_unmatched_delimiter_raises_value_error(self):
        with self.assertRaises(ValueError):
            text_to_textnodes("This has **unclosed bold text")


if __name__ == "__main__":
    unittest.main()
