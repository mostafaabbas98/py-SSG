import pprint

from blocks import markdown_to_html_node

def main():
  md = """
# Hello

### subheading

This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

```
This is text that _should_ remain
the **same** even with inline stuff
```

"""

  node = markdown_to_html_node(md)
  pprint.pprint(node)
  #<div>
  # <p>This is <b>bolded</b> paragraph text in a p tag here</p>
  # <p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p>
  #</div>

if __name__ == "__main__":
  main()