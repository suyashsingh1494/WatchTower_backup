import os
import markdown
import glob

# Get base path (where this script lives, which is team/utils)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TEAM_DIR = os.path.dirname(SCRIPT_DIR)

SOURCE_DIRS = [os.path.join(TEAM_DIR, "personas"), os.path.join(TEAM_DIR, "agile")]
ROOT_FILES = [os.path.join(TEAM_DIR, "README.md")]
OUTPUT_DIR = os.path.join(TEAM_DIR, "wiki")

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[[TITLE]] — Fleet Command Wiki</title>
    <link rel="stylesheet" href="[[ROOT_PATH]]wiki_theme.css">
</head>
<body>
    <div class="sidebar">
        <h1>Fleet Command</h1>
        <h2>Team Personas</h2>
        [[PERSONA_LINKS]]
        <h2>Project Management</h2>
        [[AGILE_LINKS]]
        <h2>Documentation</h2>
        [[DOC_LINKS]]
        <div style="margin-top: 2rem;">
            <a href="[[ROOT_PATH]]../watchtower_dashboard.html" style="color: var(--accent);">📊 System Dashboard</a>
        </div>
    </div>
    <div class="main">
        <div class="content">
            [[CONTENT]]
        </div>
    </div>
    <script>
        document.querySelectorAll('input[type="checkbox"]').forEach(cb => {
            cb.addEventListener('change', (e) => {
                const taskText = e.target.parentElement.textContent.trim();
                fetch('/update_kanban', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ task: taskText, checked: e.target.checked })
                }).then(r => r.json()).then(data => {
                    console.log('Sync complete');
                    if (window.location.href.includes('KANBAN')) location.reload();
                });
            });
        });
    </script>
</body>
</html>
"""

def get_links(directory, root_path=""):
    links = []
    if not os.path.isabs(directory):
        directory = os.path.join(TEAM_DIR, os.path.basename(directory))
    
    files = glob.glob(os.path.join(directory, "*.md"))
    for f in files:
        name = os.path.basename(f).replace(".md", "").replace("_", " ").title()
        rel_link = os.path.join(root_path, "pages", os.path.basename(f).replace(".md", ".html"))
        links.append(f'<a href="{rel_link}">{name}</a>')
    return "\n".join(links)

def build_wiki():
    print(f"[*] Starting Wiki Build in {OUTPUT_DIR}...")
    os.makedirs(os.path.join(OUTPUT_DIR, "pages"), exist_ok=True)
    
    persona_links = get_links(os.path.join(TEAM_DIR, "personas"))
    agile_links = get_links(os.path.join(TEAM_DIR, "agile"))
    doc_links = '<a href="../index.html">Home</a>'
    
    for f in ROOT_FILES:
        if not os.path.exists(f): continue
        with open(f, "r") as src:
            md_content = src.read()
            html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
            
            final_html = TEMPLATE.replace("[[TITLE]]", "Home") \
                                .replace("[[ROOT_PATH]]", "") \
                                .replace("[[PERSONA_LINKS]]", persona_links) \
                                .replace("[[AGILE_LINKS]]", agile_links) \
                                .replace("[[DOC_LINKS]]", doc_links) \
                                .replace("[[CONTENT]]", html_content)
            
            output_file = os.path.join(OUTPUT_DIR, "index.html")
            with open(output_file, "w") as out:
                out.write(final_html)
                print(f"[+] Built index.html")

    for directory in SOURCE_DIRS:
        files = glob.glob(os.path.join(directory, "*.md"))
        for f in files:
            with open(f, "r") as src:
                md_content = src.read()
                html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
                
                title = os.path.basename(f).replace(".md", "").replace("_", " ").title()
                final_html = TEMPLATE.replace("[[TITLE]]", title) \
                                    .replace("[[ROOT_PATH]]", "../") \
                                    .replace("[[PERSONA_LINKS]]", get_links(os.path.join(TEAM_DIR, "personas"), "../")) \
                                    .replace("[[AGILE_LINKS]]", get_links(os.path.join(TEAM_DIR, "agile"), "../")) \
                                    .replace("[[DOC_LINKS]]", '<a href="../index.html">Home</a>') \
                                    .replace("[[CONTENT]]", html_content)
                
                output_file = os.path.join(OUTPUT_DIR, "pages", os.path.basename(f).replace(".md", ".html"))
                with open(output_file, "w") as out:
                    out.write(final_html)
                    print(f"[+] Built {os.path.basename(output_file)}")

if __name__ == "__main__":
    build_wiki()
