
class HTMLNode:
  def __init__(self, tag=None, value=None, children=None, props=None):
    self.tag = tag
    self.value = value
    self.children = children
    self.props = props

  def to_html(self):
    raise NotImplementedError("to_html method not implemented")
  
  def props_to_html(self):
    if not self.props:
      return ""
    props_html = ""
    for prop in self.props:
      props_html += f' {prop}="{self.props[prop]}"'
    return props_html
  
  def __repr__(self) -> str:
    return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
  
class LeafNode(HTMLNode):
  def __init__(self, tag, value, props=None):
    super().__init__(tag, value, None, props)
  
  def to_html(self):
    if self.tag is None:
      return self.value if self.value else ""
    
    # Handle self-closing tags (img)
    if self.tag == "img":
      return f"<{self.tag}{self.props_to_html()} />"
    
    if not self.value:
      raise ValueError("invalid HTML: no value")
    
    return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
  
class ParentNode(HTMLNode):
  def __init__(self, tag, children, props=None):
    super().__init__(tag, None, children, props)
  
  def to_html(self):
    if not self.tag:
      raise ValueError("invalid HTML: no value")
    if not self.children:
      raise ValueError("invalid HTML: no children")
    html_str = ""
    for child in self.children:
      html_str += child.to_html()
    return f"<{self.tag}>{html_str}</{self.tag}>"