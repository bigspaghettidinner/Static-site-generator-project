import unittest
from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    
    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("Ceci n'est pas un nœud de texte", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_typediff(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_urldiff(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://greatbignodes.com")
        node2 = TextNode("This is a text node", TextType.BOLD, "https://hotnodesinyourarea.com")
        self.assertNotEqual(node, node2)

    def test_samestuff(self):
        node = TextNode("I'm the same as him", TextType.ITALIC, "https://thesame.com")
        node2 = TextNode("I'm the same as him", TextType.ITALIC, "https://thesame.com")
        self.assertEqual(node, node2)
        

if __name__ == "__main__":
    unittest.main()
