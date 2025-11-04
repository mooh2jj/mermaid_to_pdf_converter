"""
Mermaid를 실제 다이어그램으로 렌더링하는 HTML 변환기
브라우저에서 Mermaid.js를 사용하여 다이어그램을 표시
"""

import os
import re
import tempfile
import shutil
from pathlib import Path

def create_mermaid_html_converter():
    """Mermaid.js를 사용하는 HTML 변환기"""
    
    def process_markdown_file(input_path, output_path):
        """Markdown 파일을 Mermaid 지원 HTML로 변환"""
        
        try:
            # Markdown 파일 읽기
            with open(input_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Mermaid 지원 HTML 생성
            html_content = markdown_to_mermaid_html(content)
            
            # HTML 파일로 저장
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            print(f"✅ Mermaid HTML 생성 완료: {output_path}")
            print("🌐 브라우저에서 열면 Mermaid 다이어그램이 실제로 렌더링됩니다!")
            print("💡 PDF로 저장: 브라우저에서 Ctrl+P → PDF로 저장")
            return True
            
        except Exception as e:
            print(f"❌ 오류 발생: {e}")
            return False
    
    def markdown_to_mermaid_html(markdown_content):
        """Markdown을 Mermaid.js 지원 HTML로 변환"""
        
        # Mermaid 블록 찾기 및 변환
        content = markdown_content
        mermaid_blocks = re.findall(r'```mermaid\n(.*?)\n```', content, flags=re.DOTALL)
        
        # 각 Mermaid 블록을 <div class="mermaid">로 변환
        for i, block in enumerate(mermaid_blocks):
            original = f'```mermaid\n{block}\n```'
            replacement = f'<div class="mermaid" id="mermaid-{i}">\n{block.strip()}\n</div>'
            content = content.replace(original, replacement, 1)
        
        # 기본 Markdown 처리
        content = process_basic_markdown(content)
        
        # 완전한 HTML 문서 생성
        html_template = create_html_template(content, len(mermaid_blocks) > 0)
        
        return html_template
    
    def process_basic_markdown(content):
        """기본적인 Markdown → HTML 변환"""
        
        # 제목
        content = re.sub(r'^# (.*)', r'<h1>\1</h1>', content, flags=re.MULTILINE)
        content = re.sub(r'^## (.*)', r'<h2>\1</h2>', content, flags=re.MULTILINE)
        content = re.sub(r'^### (.*)', r'<h3>\1</h3>', content, flags=re.MULTILINE)
        content = re.sub(r'^#### (.*)', r'<h4>\1</h4>', content, flags=re.MULTILINE)
        
        # 강조
        content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
        content = re.sub(r'\*(.*?)\*', r'<em>\1</em>', content)
        
        # 코드 블록 (Mermaid가 아닌)
        def replace_code_block(match):
            lang = match.group(1) if match.group(1) else ''
            code = match.group(2)
            return f'<pre><code class="language-{lang}">{code}</code></pre>'
        
        content = re.sub(r'```(\w*)\n(.*?)\n```', replace_code_block, content, flags=re.DOTALL)
        
        # 인라인 코드
        content = re.sub(r'`(.*?)`', r'<code>\1</code>', content)
        
        # 링크
        content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', content)
        
        # 리스트
        lines = content.split('\n')
        processed_lines = []
        in_list = False
        
        for line in lines:
            if re.match(r'^- ', line):
                if not in_list:
                    processed_lines.append('<ul>')
                    in_list = True
                item_text = re.sub(r'^- ', '', line)
                processed_lines.append(f'<li>{item_text}</li>')
            else:
                if in_list:
                    processed_lines.append('</ul>')
                    in_list = False
                processed_lines.append(line)
        
        if in_list:
            processed_lines.append('</ul>')
        
        content = '\n'.join(processed_lines)
        
        # 단락 처리
        paragraphs = content.split('\n\n')
        processed_paragraphs = []
        
        for p in paragraphs:
            p = p.strip()
            if p and not p.startswith('<') and not p.startswith('</'):
                # 이미 HTML 태그로 시작하지 않는 텍스트만 <p>로 감싸기
                lines_in_p = p.split('\n')
                non_empty_lines = [line for line in lines_in_p if line.strip()]
                if len(non_empty_lines) == 1 and not any(tag in non_empty_lines[0] for tag in ['<h', '<ul', '<li', '<div']):
                    p = f'<p>{p}</p>'
            processed_paragraphs.append(p)
        
        content = '\n\n'.join(processed_paragraphs)
        
        return content
    
    def create_html_template(content, has_mermaid):
        """HTML 템플릿 생성"""
        
        mermaid_script = ''
        if has_mermaid:
            mermaid_script = '''
            <script src="https://cdn.jsdelivr.net/npm/mermaid@10.6.1/dist/mermaid.min.js"></script>
            <script>
                // Mermaid 초기화
                mermaid.initialize({ 
                    startOnLoad: true,
                    theme: 'default',
                    flowchart: { useMaxWidth: true },
                    sequence: { useMaxWidth: true },
                    journey: { useMaxWidth: true },
                    timeline: { useMaxWidth: true },
                    gitGraph: { useMaxWidth: true },
                    c4: { useMaxWidth: true }
                });
                
                // 페이지 로드 후 Mermaid 다이어그램 렌더링
                document.addEventListener('DOMContentLoaded', function() {
                    console.log('Mermaid 다이어그램 렌더링 시작...');
                    mermaid.run();
                });
            </script>
            '''
        
        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Mermaid Markdown Export</title>
            <style>
                body {{ 
                    font-family: Arial, sans-serif; 
                    max-width: 900px; 
                    margin: 0 auto; 
                    padding: 40px; 
                    line-height: 1.6; 
                    color: #333;
                }}
                
                /* Mermaid 다이어그램 스타일 */
                .mermaid {{
                    margin: 30px 0;
                    text-align: center;
                    background-color: #fafafa;
                    border: 1px solid #e1e5e9;
                    border-radius: 8px;
                    padding: 20px;
                }}
                
                /* 일반 스타일 */
                pre {{ 
                    background-color: #f8f8f8; 
                    padding: 20px; 
                    border-radius: 8px;
                    overflow-x: auto;
                    border-left: 4px solid #007acc;
                    margin: 20px 0;
                }}
                
                code {{
                    background-color: #f1f3f4;
                    padding: 3px 6px;
                    border-radius: 4px;
                    font-family: 'Courier New', 'Monaco', monospace;
                    font-size: 0.9em;
                }}
                
                pre code {{
                    background-color: transparent;
                    padding: 0;
                }}
                
                h1, h2, h3, h4 {{
                    margin-top: 40px;
                    margin-bottom: 16px;
                }}
                
                h1 {{ 
                    color: #1a73e8; 
                    border-bottom: 3px solid #1a73e8;
                    padding-bottom: 8px;
                }}
                h2 {{ 
                    color: #1967d2; 
                    border-bottom: 2px solid #e8f0fe;
                    padding-bottom: 6px;
                }}
                h3 {{ color: #5f6368; }}
                h4 {{ color: #70757a; }}
                
                ul {{ 
                    margin: 16px 0; 
                    padding-left: 32px; 
                }}
                
                li {{ 
                    margin: 8px 0; 
                    line-height: 1.5;
                }}
                
                p {{
                    margin: 16px 0;
                }}
                
                strong {{
                    color: #1a73e8;
                    font-weight: 600;
                }}
                
                em {{
                    color: #5f6368;
                    font-style: italic;
                }}
                
                a {{
                    color: #1a73e8;
                    text-decoration: none;
                }}
                
                a:hover {{
                    text-decoration: underline;
                }}
                
                /* 인쇄 스타일 */
                @media print {{
                    body {{ 
                        margin: 0; 
                        padding: 20px;
                        font-size: 12pt;
                    }}
                    
                    .mermaid {{ 
                        background-color: white !important;
                        border: 1px solid #ccc !important;
                        break-inside: avoid;
                    }}
                    
                    h1, h2, h3 {{
                        break-after: avoid;
                    }}
                    
                    pre {{
                        break-inside: avoid;
                    }}
                }}
                
                @page {{ 
                    margin: 2cm; 
                    size: A4;
                }}
                
                /* 로딩 애니메이션 */
                .mermaid-loading {{
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100px;
                    color: #666;
                }}
            </style>
            {mermaid_script}
        </head>
        <body>
            {content}
            
            <div style="margin-top: 60px; padding: 25px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 10px;">
                <h4 style="color: white; margin-top: 0;">📊 Mermaid 다이어그램 PDF 변환 가이드</h4>
                <ol style="margin: 0; padding-left: 20px;">
                    <li>다이어그램이 모두 로드될 때까지 기다리세요</li>
                    <li><strong>Ctrl+P</strong> (Windows) 또는 <strong>⌘+P</strong> (Mac) 눌러 인쇄 대화상자 열기</li>
                    <li>대상을 <strong>"PDF로 저장"</strong> 선택</li>
                    <li>필요시 여백과 크기 조정</li>
                    <li>저장 완료!</li>
                </ol>
                <p style="margin: 15px 0 0 0; font-size: 0.9em; opacity: 0.9;">
                    💡 <em>다이어그램이 잘리는 경우 브라우저 확대/축소(Ctrl + 마우스휠)를 조정해보세요.</em>
                </p>
            </div>
        </body>
        </html>
        """
        
        return html_template
    
    return process_markdown_file

def main():
    """실행 예제"""
    import sys
    
    if len(sys.argv) < 2:
        print("사용법: python mermaid_html_converter.py input.md [output.html]")
        return
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else input_file.replace('.md', '_mermaid.html')
    
    converter = create_mermaid_html_converter()
    converter(input_file, output_file)

if __name__ == '__main__':
    main()