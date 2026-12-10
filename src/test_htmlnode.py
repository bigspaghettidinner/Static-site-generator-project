import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):

	def test_propsNone(self):
		node = HTMLNode()
		self.assertEqual(node.props_to_html(), "")

	def test_propsEmpty(self):
                node = HTMLNode(props={})          
                self.assertEqual(node.props_to_html(), "")

	def test_propsGuineaPigs(self):
                node = HTMLNode(props={"guineapigs": "https://guineapigs.com"})          
                self.assertEqual(node.props_to_html(), ' guineapigs="https://guineapigs.com"')

	def test_leaf_to_html_p(self):
                node = LeafNode("p", "Hello, world!")
                self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

	def test_to_html_no_value(self):
		node = LeafNode("p", None)
		with self.assertRaises(ValueError):
			node.to_html()

	def test_to_html_with_children(self):
		child_node = LeafNode("span", "child")
		parent_node = ParentNode("div", [child_node])
		self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

	def test_to_html_with_grandchildren(self):
		grandchild_node = LeafNode("b", "grandchild")
		child_node = ParentNode("span", [grandchild_node])
		parent_node = ParentNode("div", [child_node])
		self.assertEqual(
			parent_node.to_html(),
			"<div><span><b>grandchild</b></span></div>",
		)


if __name__ == "__main__":
    unittest.main()
