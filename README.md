# Markdown to HTML Converter (Mermaid + Code Highlight)

Mermaid 다이어그램과 코드 하이라이트를 지원하는 Markdown → HTML 변환기입니다.

## 🌟 주요 기능

- **Mermaid 다이어그램 지원**: ````mermaid` 블록을 자동으로 렌더링
- **코드 하이라이트**: Pygments를 사용한 다양한 프로그래밍 언어 구문 강조
- **다크모드 지원**: 시스템 설정에 따른 자동 다크/라이트 모드
- **반응형 디자인**: 모바일 및 데스크톱 최적화
- **커스터마이징 가능**: Mermaid 테마 및 제목 설정 지원

## 🚀 설치 및 요구사항

### 필요한 패키지 설치

```bash
pip install markdown pymdown-extensions pygments
```

### 요구사항

- Python 3.6+
- markdown
- pygments
- pymdown-extensions

## 📖 사용법

### 기본 사용법

```bash
python md2html_mermaid.py input.md
```

### 고급 옵션

```bash
python md2html_mermaid.py input.md -o output.html --title "내 문서" --mermaid-theme forest
```

### 샘플 실행 예제

```bash
python md2html_mermaid.py sample.md --title "샘플 문서" --mermaid-theme dark
# 결과: sample.html 생성 (브라우저에서 열면 다이어그램 자동 렌더링)
```

> **💡 팁**: Mermaid 테마는 `--mermaid-theme`로 바꿀 수 있어요. (default, dark, forest 등)

### 명령행 옵션

| 옵션              | 설명                    | 기본값            |
| ----------------- | ----------------------- | ----------------- |
| `input`           | 입력 Markdown 파일 경로 | (필수)            |
| `-o, --output`    | 출력 HTML 파일 경로     | `입력파일명.html` |
| `--title`         | HTML 제목 설정          | `"Document"`      |
| `--mermaid-theme` | Mermaid 테마 선택       | `"default"`       |

### Mermaid 테마 옵션

- `default` - 기본 테마
- `neutral` - 중성 테마
- `dark` - 다크 테마
- `forest` - 포레스트 테마 (권장)
- `base` - 베이스 테마
- `null` - 테마 없음

## 📝 지원하는 Markdown 기능

### 기본 Markdown

- 제목 (H1-H6)
- 목록 (순서, 비순서)
- 링크 및 이미지
- 테이블
- 인용문
- 굵게/기울임체

### 확장 기능

- **TOC (목차)**: 자동 목차 생성
- **코드 하이라이트**: Python, JavaScript, Java 등 다양한 언어 지원
- **작업 목록**: `- [ ]` 체크박스 형태
- **이모지**: `:smile:` 형태 지원
- **속성 목록**: HTML 속성 추가
- **경고 상자**: `!!! note` 형태

### Mermaid 다이어그램

```mermaid
graph TD
    A[시작] --> B{조건 확인}
    B -->|Yes| C[처리]
    B -->|No| D[종료]
    C --> D
```

### 코드 하이라이트 예시

```python
def convert_markdown_to_html(md_text: str, title: str, mermaid_theme: str) -> str:
    """
    Markdown 텍스트를 HTML로 변환합니다.
    """
    extensions = [
        "toc",
        "tables",
        "fenced_code",
        "codehilite",
        "pymdownx.superfences"
    ]
    return markdown.markdown(md_text, extensions=extensions)
```

## 📁 프로젝트 구조

```
mermaidToPDFConverter/
├── md2html_mermaid.py          # 메인 변환 스크립트
├── README.md                   # 이 파일
├── requirements.txt            # 의존성 패키지 목록
├── sample.md                   # 샘플 마크다운 파일
└── Zero_Emission_Vehicle_프로토콜.md  # 예제 문서
```

## 🎨 HTML 출력 특징

### 반응형 디자인

- 최대 너비 980px로 제한
- 모바일 친화적 뷰포트 설정
- 자동 여백 조정

### 다크모드 지원

```css
@media (prefers-color-scheme: dark) {
  body {
    background: #0b0c0f;
    color: #e6e6e6;
  }
  a {
    color: #9ecbff;
  }
}
```

### 한국어 폰트 최적화

```css
font-family: system-ui, -apple-system, Segoe UI, Roboto, Noto Sans KR, Arial, Apple
    Color Emoji;
```

## 🔧 커스터마이징

### Mermaid 설정 변경

`HTML_TEMPLATE` 내 Mermaid 초기화 부분을 수정하여 추가 옵션 설정 가능:

```javascript
mermaid.initialize({
  startOnLoad: true,
  theme: "{mermaid_theme}",
  flowchart: { useMaxWidth: true },
});
```

### 스타일 커스터마이징

`HTML_TEMPLATE`의 `<style>` 섹션을 수정하여 CSS 스타일 변경 가능

## 📋 사용 예시

### 1. 기본 변환

```bash
python md2html_mermaid.py document.md
# 결과: document.html
```

### 2. 커스텀 출력 및 제목

```bash
python md2html_mermaid.py report.md -o final_report.html --title "최종 보고서"
```

### 3. 다크 테마로 변환

```bash
python md2html_mermaid.py flowchart.md --mermaid-theme dark
```

## 🐛 문제 해결

### 한글 인코딩 문제

- 입력 파일이 UTF-8로 저장되어 있는지 확인
- Windows에서는 메모장 대신 VS Code 등 사용 권장

### Mermaid 렌더링 안됨

- 인터넷 연결 확인 (CDN 사용)
- 브라우저에서 JavaScript 활성화 확인

### 코드 하이라이트 안됨

- `pygments` 패키지 설치 확인
- 코드 블록의 언어 지정이 올바른지 확인

## 📄 라이선스

MIT License

## 🤝 기여하기

1. Fork this repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 문의사항

이슈가 있거나 개선 사항이 있다면 GitHub Issues를 통해 알려주세요.

---

**Made with ❤️ for better Markdown experience**
