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
