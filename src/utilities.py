import re
import os
import shutil

from blocks import markdown_to_html_node

def copy_static_to_public(dir = '.'):
  src = "static"
  dst = "docs"

  if os.path.exists(dst):
    shutil.rmtree(dst)
  os.makedirs(dst)

  def copy_recursive(s, d):
    for file in os.listdir(s):
      src_path = os.path.join(s, file)
      dst_path = os.path.join(d, file)
      if os.path.isdir(src_path):
        os.makedirs(dst_path, exist_ok=True)
        copy_recursive(src_path, dst_path)
      else:
        shutil.copy2(src_path, dst_path)
  copy_recursive(src, dst)

def extract_title(markdown: str):
  splits = markdown.splitlines()
  for line in splits:
    if line.startswith("# ") and not line.startswith("##"):
      return line[2:].strip()
  raise Exception("No header")

def generate_page(from_path, template_path, dest_path, basepath):
  print(f"Generating page from {from_path} to {dest_path} using {template_path}")
  with open(from_path, "r", encoding="utf-8") as f:
    from_markdown = f.read()
  with open(template_path, "r", encoding="utf-8") as f:
    template_markdown = f.read()
  
  from_html_node = markdown_to_html_node(from_markdown)
  content = from_html_node.to_html()
  title = extract_title(from_markdown)

  template_html = template_markdown.replace('{{ Title }}', title)
  template_html = template_html.replace('{{ Content }}', content)
  template_html = template_html.replace('href="/', f'href="{basepath}"')
  template_html = template_html.replace('src="/', f'src="{basepath}"')

  dir_path = os.path.dirname(dest_path)
  if dir_path:
    os.makedirs(dir_path, exist_ok=True)
  with open(dest_path, "w", encoding="utf-8") as f:
    f.write(template_html)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
  entries = os.listdir(dir_path_content)
  for entry in entries:
    entry_path = os.path.join(dir_path_content, entry)
    if os.path.isfile(entry_path):
      if entry.endswith('.md'):
        html_path = os.path.join(dest_dir_path, entry[:-3] + '.html')
        generate_page(entry_path, template_path, html_path, basepath)
    else:
      new_dest_dir = os.path.join(dest_dir_path, entry)
      generate_pages_recursive(entry_path, template_path, new_dest_dir, basepath)