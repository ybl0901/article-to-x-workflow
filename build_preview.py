import re
import base64
import pathlib
import markdown

ROOT = pathlib.Path(__file__).parent
MD = ROOT / "x_article.md"
HTML = ROOT / "x_article_preview.html"

content = MD.read_text(encoding="utf-8")

# Replace image references with base64 data URIs

def img_to_b64(match):
    alt = match.group(1)
    rel_path = match.group(2)
    img_path = ROOT / rel_path
    if not img_path.exists():
        return match.group(0)
    data = img_path.read_bytes()
    mime = "image/jpeg" if img_path.suffix.lower() in (".jpg", ".jpeg") else "image/png"
    b64 = base64.b64encode(data).decode("ascii")
    return f'![{alt}](data:{mime};base64,{b64})'

content = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', img_to_b64, content)

# Convert markdown to HTML
html_body = markdown.markdown(
    content,
    extensions=["extra", "nl2br", "toc"],
    extension_configs={"toc": {"permalink": False}}
)

# Wrap in a clean X-article-like page
html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>我用 AI 搭建的内容工作流：从口播到全平台分发</title>
<style>
  :root {{
    --bg: #ffffff;
    --fg: #0f1419;
    --muted: #536471;
    --border: #eff3f4;
    --accent: #1d9bf0;
    --code-bg: #f7f9f9;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{
      --bg: #000000;
      --fg: #e7e9ea;
      --muted: #71767b;
      --border: #2f3336;
      --code-bg: #16181c;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
    background: var(--bg);
    color: var(--fg);
    line-height: 1.75;
  }}
  .container {{
    max-width: 680px;
    margin: 0 auto;
    padding: 40px 20px;
  }}
  h1 {{
    font-size: 32px;
    line-height: 1.25;
    font-weight: 800;
    margin: 0 0 16px;
    letter-spacing: -0.02em;
  }}
  h2 {{
    font-size: 22px;
    font-weight: 700;
    margin: 40px 0 16px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
  }}
  h3 {{
    font-size: 18px;
    font-weight: 700;
    margin: 28px 0 12px;
  }}
  p {{
    margin: 0 0 18px;
    font-size: 17px;
  }}
  a {{ color: var(--accent); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  img {{
    display: block;
    max-width: 100%;
    height: auto;
    margin: 24px auto;
    border-radius: 12px;
    border: 1px solid var(--border);
  }}
  blockquote {{
    margin: 20px 0;
    padding: 16px 20px;
    border-left: 4px solid var(--accent);
    background: var(--code-bg);
    border-radius: 0 12px 12px 0;
    color: var(--muted);
  }}
  blockquote p {{ margin: 0; font-size: 16px; }}
  pre {{
    background: var(--code-bg);
    padding: 20px;
    border-radius: 12px;
    overflow-x: auto;
    border: 1px solid var(--border);
    margin: 20px 0;
  }}
  code {{
    font-family: "SF Mono", Monaco, "Cascadia Code", "Fira Code", monospace;
    font-size: 14px;
    background: var(--code-bg);
    padding: 2px 6px;
    border-radius: 4px;
  }}
  pre code {{ background: transparent; padding: 0; }}
  hr {{
    border: 0;
    border-top: 1px solid var(--border);
    margin: 36px 0;
  }}
  strong {{ font-weight: 700; }}
  .meta {{
    color: var(--muted);
    font-size: 15px;
    margin-bottom: 28px;
  }}
  .cover {{ border-radius: 16px; margin-bottom: 28px; }}
  ol, ul {{ font-size: 17px; margin: 0 0 18px 24px; padding: 0; }}
  li {{ margin-bottom: 8px; }}
</style>
</head>
<body>
<div class="container">
{html_body}
</div>
</body>
</html>
"""

HTML.write_text(html, encoding="utf-8")
print(f"Wrote {HTML}")
print(f"Size: {HTML.stat().st_size / 1024 / 1024:.2f} MB")
