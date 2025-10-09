import re
from enum import Enum

from htmlnode import ParentNode
from utility import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node

class BlockType(Enum):
  p = 'paragraph'
  h = 'heading'
  c = 'code'
  q = 'quote'
  ul = 'unordered_list'
  ol = 'ordered_list'

def markdown_to_blocks(markdown: str):
  splits = markdown.split("\n\n")
  blocks = []
  for split in splits:
    if split == "":
      continue
    blocks.append(split.strip())
  return blocks

def block_to_block_type(block):
    lines = block.split("\n")
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.h
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.c
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.p
        return BlockType.q
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.p
        return BlockType.ul
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.p
            i += 1
        return BlockType.ol
    return BlockType.p

def markdown_to_html_node(markdown):
  blocks = markdown_to_blocks(markdown)
  nodes = []
  for block in blocks:
    block_type = block_to_block_type(block)
    # print(block_type.name)
    if block_type == BlockType.p:
      lines = block.split("\n")
      paragraph = " ".join(lines)
      children = text_to_children(paragraph)
      nodes.append(ParentNode('p', children))
    if block_type == BlockType.h:
      level = 0
      for char in block:
          if char == "#":
              level += 1
          else:
              break
      if level + 1 >= len(block):
          raise ValueError(f"invalid heading level: {level}")
      text = block[level + 1 :]
      children = text_to_children(text)
      nodes.append(ParentNode(f'h{level}', children))
    if block_type == BlockType.c:
      if not block.startswith("```") or not block.endswith("```"):
          raise ValueError("invalid code block")
      text = block[4:-3]
      raw_text_node = TextNode(text, TextType.TEXT)
      child = text_node_to_html_node(raw_text_node)
      code = ParentNode("code", [child])
      nodes.append(ParentNode("pre", [code]))
    if block_type == BlockType.ol:
      items = block.split("\n")
      html_items = []
      for item in items:
          text = item[3:]
          children = text_to_children(text)
          html_items.append(ParentNode("li", children))
      nodes.append(ParentNode("ol", html_items))
    if block_type == BlockType.ul:
      items = block.split("\n")
      html_items = []
      for item in items:
          text = item[2:]
          children = text_to_children(text)
          html_items.append(ParentNode("li", children))
      nodes.append(ParentNode("ul", html_items))
    if block_type == BlockType.q:
      lines = block.split("\n")
      new_lines = []
      for line in lines:
          if not line.startswith(">"):
              raise ValueError("invalid quote block")
          new_lines.append(line.lstrip(">").strip())
      content = " ".join(new_lines)
      children = text_to_children(content)
      nodes.append(ParentNode("blockquote", children))
    # raise ValueError(f"Invalid markdown type {block_type.value}")
  return ParentNode('div', nodes)


def text_to_children(text):
  text_nodes = text_to_textnodes(text)
  children = []
  for text_node in text_nodes:
      html_node = text_node_to_html_node(text_node)
      children.append(html_node)
  return children