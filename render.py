import os

def renderHTML(content: str, metadata: dict, template_path: str, output_path: str, format_vars: dict):
    html_file = ""
    with open(template_path, encoding='utf-8') as file:
        html_file = file.read()

    for k in metadata.keys():
        html_file = replacePlaceholder(html_file, "{" + k + "}", metadata[k])
    
    for k in format_vars.keys():
         html_file = replacePlaceholder(html_file, "{" + k + "}", format_vars[k])

    html_file = replacePlaceholder(html_file, "{content}", content)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(html_file)

def replacePlaceholder(html_body, placeholder, value):
    return html_body.replace(placeholder, value)
