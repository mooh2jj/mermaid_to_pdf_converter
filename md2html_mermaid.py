#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Markdown → HTML 변환기 (Mermaid + 코드 하이라이트 지원)
- ```mermaid 블록은 <div class="mermaid">...</div> 로 변환
- ```python 등 코드블록은 Pygments로 하이라이트
- 기본 템플릿에 Mermaid JS와 간단한 스타일 포함
"""

import argparse
from pathlib import Path
import markdown
from pygments.formatters import HtmlFormatter

# --- Mermaid용 커스텀 fence 포맷터 (pymdownx.superfences와 사용) ---
def _mermaid_format(source, language, class_name, options, md, **kwargs):
    # source는 fence 내부의 원문. 그대로 <div class="mermaid">에 넣는다.
    return f'<div class="mermaid">\n{source}\n</div>'

HTML_TEMPLATE = """<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title}</title>
  <style>
    /* 본문 기본 가독성 */
    body {{
      max-width: 980px;
      margin: 2rem auto;
      padding: 0 1rem;
      line-height: 1.7;
      font-family: system-ui, -apple-system, Segoe UI, Roboto, Noto Sans KR, Arial, Apple Color Emoji, Segoe UI Emoji;
    }}
    h1, h2, h3, h4, h5, h6 {{ line-height: 1.3; }}
    pre {{ overflow-x: auto; padding: 1rem; border-radius: 8px; }}
    code {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}

    /* 토글 가능한 다크모드(선호색상 기반) */
    @media (prefers-color-scheme: dark) {{
      body {{ background: #0b0c0f; color: #e6e6e6; }}
      a {{ color: #9ecbff; }}
      blockquote {{ color: #c9d1d9; border-left: 4px solid #30363d; }}
    }}

    /* Mermaid 컨테이너 여백 */
    .mermaid {{ margin: 1rem 0; }}

    /* Pygments 스타일 삽입 */
    {pygments_css}
  </style>

  <!-- Mermaid JS (브라우저 렌더링) -->
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
  <script>
    // 페이지 로드시 자동 렌더링
    mermaid.initialize({{ startOnLoad: true, theme: "{mermaid_theme}" }});
  </script>
</head>
<body>
<main>
{content}
</main>
</body>
</html>
"""

def convert_markdown_to_html(md_text: str, title: str, mermaid_theme: str) -> str:
    """
    md_text를 HTML 본문으로 변환하고, 템플릿에 머리말/스타일을 주입한다.
    """
    # 코드 하이라이트용 CSS 생성
    pygments_css = HtmlFormatter(style="default").get_style_defs('.codehilite')

    # Markdown 확장 구성
    extensions = [
        "toc",
        "tables",
        "fenced_code",
        "codehilite",           # Pygments 하이라이트
        "attr_list",
        "admonition",
        "pymdownx.extra",       # 여러 편의 기능(=extra 묶음)
        "pymdownx.superfences", # 커스텀 펜스(mermaid) 지원
        "pymdownx.highlight",
        "pymdownx.tasklist",
        "pymdownx.emoji",
    ]

    # superfences에 mermaid 커스텀 펜스 등록
    extension_configs = {
        "codehilite": {
            "guess_lang": False,
            "noclasses": False,  # .codehilite 클래스 사용(스타일 주입과 연동)
            "pygments_style": "default",
        },
        "pymdownx.superfences": {
            "custom_fences": [
                {
                    "name": "mermaid",
                    "class": "mermaid",
                    "format": _mermaid_format
                }
            ]
        },
        "pymdownx.highlight": {
            "use_pygments": True,
        },
        "pymdownx.tasklist": {
            "custom_checkbox": True
        }
    }

    html_body = markdown.markdown(
        md_text,
        extensions=extensions,
        extension_configs=extension_configs,
        output_format="html5"
    )

    full_html = HTML_TEMPLATE.format(
        title=title,
        content=html_body,
        pygments_css=pygments_css,
        mermaid_theme=mermaid_theme
    )
    return full_html

def main():
    parser = argparse.ArgumentParser(
        description="Mermaid + 코드 하이라이트 지원하는 Markdown → HTML 변환기"
    )
    parser.add_argument("input", help="입력 Markdown 파일 경로 (예: README.md)")
    parser.add_argument("-o", "--output", help="출력 HTML 파일 경로 (기본: 입력파일명.html)")
    parser.add_argument("--title", default="Document", help="HTML <title> 값")
    parser.add_argument("--mermaid-theme",
                        choices=["default", "neutral", "dark", "forest", "base", "null"],
                        default="default",
                        help="Mermaid 테마 (브라우저 렌더링 시 적용)")
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.exists():
        raise FileNotFoundError(f"입력 파일을 찾을 수 없습니다: {in_path}")

    md_text = in_path.read_text(encoding="utf-8")
    html = convert_markdown_to_html(
        md_text=md_text,
        title=args.title,
        mermaid_theme=args.mermaid_theme
    )

    out_path = Path(args.output) if args.output else in_path.with_suffix(".html")
    out_path.write_text(html, encoding="utf-8")
    print(f"✅ 변환 완료: {out_path}")

if __name__ == "__main__":
    main()
