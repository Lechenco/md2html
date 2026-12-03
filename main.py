import markdown
import argparse
import os
from utils import getRelativePath, getPath
from render import renderHTML
from reader import readMarkdownFile

from markdown_gfm_admonition import GfmAdmonitionExtension

parser = argparse.ArgumentParser(description="Render Markdown as HTML")
parser.add_argument("--input", "-i", type=str, help="Path to the markdown input file", required=True)
parser.add_argument("--output", "-o", type=str, help="Path to the rendered HTML output file", required=True)
parser.add_argument("--style", "-s", type=str, help="Path to the css extra styles file", required=False)
parser.add_argument("--template", "-t", type=str, help="Path to HTML template file", default="./templates/example.html")

args = parser.parse_args()

input_path = getPath(args.input)
output_path = getPath(args.output)
template_path = getPath(args.template)


asset_path = getRelativePath(output_path, "./assets/styles.css")
format_vars = {
        "css_styles": asset_path,
        "custom_styles": getRelativePath(output_path, getPath(args.style)) if args.style is not None else ""
        }

def main():
    print("Rendenrizando arquivo HTML")
    metadata, md_file = readMarkdownFile(input_path)
    html_parsed = markdown.markdown(md_file, 
        extensions=['tables', 'fenced_code', 'codehilite', GfmAdmonitionExtension()])

    renderHTML(html_parsed, metadata, template_path, output_path, format_vars)
    print(f"Html renderizado em {output_path}")

if __name__ == '__main__':
    main()
