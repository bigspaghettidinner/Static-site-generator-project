import re

from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode, ParentNode

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_node_list = []
    for old_node in old_nodes:
            if old_node.text_type != TextType.TEXT:
                    new_node_list.append(old_node)
                    continue

            parts = old_node.text.split(delimiter)

            if len(parts) % 2 == 0:
                        raise Exception("Invalid Markdown syntax")

            for i in range(len(parts)):
                        part = parts[i]

                        if part == "":
                            continue

                        if i % 2 == 0:
                            chosen_type = TextType.TEXT
                        else:
                            chosen_type = text_type

                        new_node_list.append(TextNode(part, chosen_type))

    return new_node_list

def extract_markdown_images(text):
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    tuple_list = re.findall(pattern, text)
    return tuple_list

def extract_markdown_links(text):
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    anchor_tuples = re.findall(pattern, text)
    return anchor_tuples

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_node_list = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_node_list.append(old_node)
            continue

        images = extract_markdown_images(old_node.text)
        current_text = old_node.text

        if len(images) == 0:
            new_node_list.append(old_node)
            continue

        for image in images:
            image_markdown = f"![{image[0]}]({image[1]})"
            sections = current_text.split(image_markdown, 1)

            if sections[0]:
                new_node_list.append(TextNode(sections[0], TextType.TEXT))
            
            new_node_list.append(TextNode(image[0], TextType.IMAGE, image[1]))

            current_text = sections[1]       
 
        if current_text:
            new_node_list.append(TextNode(current_text, TextType.TEXT))

    return new_node_list

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_node_list = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_node_list.append(old_node)
            continue

        links = extract_markdown_links(old_node.text)
        current_text = old_node.text
   
        if len(links) == 0:
            new_node_list.append(old_node)
            continue
        
        for link in links:
            link_markdown = f"[{link[0]}]({link[1]})"
            sections = current_text.split(link_markdown, 1) 

            if sections[0]:      
                new_node_list.append(TextNode(sections[0], TextType.TEXT))
            
            new_node_list.append(TextNode(link[0], TextType.LINK, link[1]))
        
            current_text = sections[1]
        
        if current_text:
            new_node_list.append(TextNode(current_text, TextType.TEXT))
    
    return new_node_list

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)

    return nodes
