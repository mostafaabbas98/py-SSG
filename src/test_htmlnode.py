import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
  def test_missing_children(self):
    node = HTMLNode("a", "hello")
    self.assertEqual(node.children, None)
    self.assertNotEqual(node.props, {})

  def test_props_to_html(self):
    node = HTMLNode("a", "hello", None, {"href":"www"})
    self.assertEqual(node.props_to_html(), 'href="www"')

  def test_props_to_html_multi(self):
    node = HTMLNode("a", "hello", None, {"href":"www.google.com", "target":"_blank"})
    self.assertEqual(node.props_to_html(), 'href="www.google.com" target="_blank"')

if __name__ == "__main__":
  unittest.main()