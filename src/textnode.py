import re
from enum import Enum

from htmlnode import LeafNode

class TextType(Enum):
  TEXT = "text"
  BOLD = 'bold'
  ITALIC = 'italic'
  CODE = 'code'
  LINK = 'link'
  IMG = 'image'

class TextNode:
  def __init__(self, text, text_type:TextType, url=None):
    self.text = text
    self.text_type = text_type
    self.url = url

  def __eq__(self, value):
    if not isinstance(value, TextNode):
      return NotImplemented
    return self.text == value.text and self.text_type == value.text_type and self.url == value.url

  def __repr__(self):
    return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
  
def text_node_to_html_node(text_node: TextNode):
  if text_node.text_type == TextType.TEXT:
    return LeafNode(None, text_node.text)
  elif text_node.text_type == TextType.BOLD:
    return LeafNode("b", text_node.text)
  elif text_node.text_type == TextType.ITALIC:
    return LeafNode("i", text_node.text)
  elif text_node.text_type == TextType.CODE:
    return LeafNode("code", text_node.text)
  elif text_node.text_type == TextType.LINK:
    return LeafNode("a", text_node.text, {"href": text_node.url})
  elif text_node.text_type == TextType.IMG:
    return LeafNode("img", "", {'src': text_node.url, 'alt': text_node.text})
  else:
    raise ValueError(f"invalid text type: {text_node.text_type}")

def text_to_textnodes(text):
  nodes = [TextNode(text, TextType.TEXT)]
  nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
  nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
  nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
  nodes = split_nodes_image(nodes)
  nodes = split_nodes_link(nodes)
  return nodes

def split_nodes_delimiter(old_nodes, delimiter: str, text_type: TextType):
  if old_nodes is None or len(old_nodes) == 0:
    raise ValueError("Empty List!")
  new_nodes = []
  for node in old_nodes:
    if node.text_type == TextType.TEXT and delimiter in node.text:
      parts = node.text.split(delimiter)
      if len(parts) % 2 != 1:
        raise ValueError(f"Invalid Markdown syntax: missing closing delimiter '{delimiter}'")
      for i, part in enumerate(parts):
        if i % 2 == 0:
          if part:
            new_nodes.append(TextNode(part, TextType.TEXT))
        else:
          if part:
            new_nodes.append(TextNode(part, text_type))
    else:
      new_nodes.append(node)
  return new_nodes

def split_nodes_image(old_nodes):
  if old_nodes is None or len(old_nodes) == 0:
    raise ValueError("Empty List!")
  new_nodes = []
  for node in old_nodes:
      images = extract_markdown_images(node.text)
      if not images:
        new_nodes.append(node)
        continue
      curr_index = 0
      text = node.text
      for img_alt, img_url in images:
        image_markdown = f"![{img_alt}]({img_url})"
        start_index = text.find(image_markdown, curr_index)
        if start_index > curr_index:
          new_nodes.append(TextNode(text[curr_index:start_index], TextType.TEXT))
        new_nodes.append(TextNode(img_alt, TextType.IMG, img_url))
        curr_index = start_index + len(image_markdown)
      if curr_index < len(text):
        new_nodes.append(TextNode(text[curr_index:], TextType.TEXT))
  return new_nodes

def split_nodes_link(old_nodes):
  if old_nodes is None or len(old_nodes) == 0:
    raise ValueError("Empty List!")
  new_nodes = []
  for node in old_nodes:
      links = extract_markdown_links(node.text)
      if not links:
        new_nodes.append(node)
        continue
      curr_index = 0
      text = node.text
      for link_alt, link_url in links:
        link_markdown = f"[{link_alt}]({link_url})"
        start_index = text.find(link_markdown, curr_index)
        if start_index > curr_index:
          new_nodes.append(TextNode(text[curr_index:start_index], TextType.TEXT))
        new_nodes.append(TextNode(link_alt, TextType.LINK, link_url))
        curr_index = start_index + len(link_markdown)
      if curr_index < len(text):
        new_nodes.append(TextNode(text[curr_index:], TextType.TEXT))
  return new_nodes

def extract_markdown_images(text):
  regex = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
  return re.findall(regex, text)

def extract_markdown_links(text):
  regex = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
  return re.findall(regex, text)

