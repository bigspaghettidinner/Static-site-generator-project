class HTMLNode:
	def __init__(self, tag=None, value=None, children=None, props=None):
		self.tag = tag
		self.value = value
		self.children = children
		self.props = props

	def to_html(self):
		raise NotImplementedError("Not implemented")

	def props_to_html(self):
		if self.props is None or self.props == {}:
			return ""
		result = ""
		
		for key in self.props:
			result += f' {key}="{self.props[key]}"'
		return result

	def __repr__(self):
		return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
		

class LeafNode(HTMLNode):
	def __init__(self, tag, value, props=None):
		super().__init__(tag=tag, value=value, children=None, props=props)

	def to_html(self):
		if self.value is None:
			raise ValueError("Leaf nodes must have a value")

		if not self.tag:
			return self.value

		else:
			return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

	def __repr__(self):
                return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
	def __init__(self, tag, children, props=None):
		super().__init__(tag=tag, children=children, props=props)
	
	def to_html(self):
		if not self.tag:
			raise ValueError("Must have tag")
		if self.children is None:
			raise ValueError("Must have children")

		children_html = ""
		for child in self.children:
			children_html += child.to_html()		

		return f"<{self.tag}>{children_html}</{self.tag}>"
