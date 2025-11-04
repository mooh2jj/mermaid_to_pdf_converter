# Mermaid to PDF Converter

Markdown 파일에 포함된 Mermaid 다이어그램을 PDF로 변환하는 Python 도구입니다.

## 🚀 기능

- Markdown 파일의 Mermaid 다이어그램을 자동으로 감지
- Windows 호환성 개선된 다중 변환 방식 지원
- 기본 HTML 변환으로 브라우저를 통한 PDF 생성
- 다양한 Mermaid 다이어그램 유형 지원 (플로우차트, 시퀀스, 간트 차트 등)
- 일반 Markdown 문법 완전 지원 (테이블, 코드 블록, 목록 등)

## 📦 설치

### 1. 기본 패키지 설치 (필수)

```bash
pip install markdown==3.5.1 Pillow==10.1.0
```

### 2. 고급 PDF 기능 (선택)

```bash
# wkhtmltopdf 방식 (권장)
pip install pdfkit

# 또는 reportlab 방식
pip install reportlab==4.0.7
```

### 3. Mermaid CLI 설치 (Mermaid 다이어그램용)

```bash
npm install -g @mermaid-js/mermaid-cli
```

## 💻 사용법

### ⭐ 가장 쉬운 방법 (기본 변환기)

```bash
# 기본 변환 (HTML 생성 → 브라우저에서 PDF로 인쇄)
python basic_converter.py input.md output.html

# 간단 테스트
python test_basic.py
```

### 고급 사용법

```bash
# 완전 자동 PDF 변환 (Mermaid CLI 필요)
python simple_mermaid_converter.py input.md output.pdf

# 예제 실행
python example_usage.py
```

### Python 코드에서 사용

```python
# 기본 방식 (가장 안정적)
from basic_converter import create_basic_converter
converter = create_basic_converter()
converter('input.md', 'output.html')

# 고급 방식
from simple_mermaid_converter import SimpleMermaidToPDFConverter
converter = SimpleMermaidToPDFConverter()
converter.convert('input.md', 'output.pdf')
```

## 📝 지원하는 Mermaid 다이어그램

- **플로우차트**: `graph TD`, `graph LR`, `flowchart`
- **시퀀스 다이어그램**: `sequenceDiagram`
- **클래스 다이어그램**: `classDiagram`
- **상태 다이어그램**: `stateDiagram`
- **간트 차트**: `gantt`
- **파이 차트**: `pie`
- **Git 그래프**: `gitgraph`
- **ER 다이어그램**: `erDiagram`

## 📋 입력 파일 예제

````markdown
# 제목

## 플로우차트

\```mermaid
graph TD
A[시작] --> B{조건}
B -->|예| C[작업]
B -->|아니오| D[종료]
\```

## 시퀀스 다이어그램

\```mermaid
sequenceDiagram
A->>B: 메시지
B-->>A: 응답
\```
````

## 🛠️ 의존성

- **Python 3.7+**
- **markdown**: Markdown → HTML 변환
- **weasyprint**: HTML → PDF 변환
- **Pillow**: 이미지 처리
- **Node.js**: Mermaid CLI 실행용

## 🔧 문제 해결

### Mermaid CLI가 설치되지 않은 경우

```bash
npm install -g @mermaid-js/mermaid-cli
```

### WeasyPrint 설치 오류 (Windows)

1. GTK+ for Windows 설치
2. 또는 Docker 사용 권장

### 폰트 관련 오류

시스템에 따라 폰트 설정이 필요할 수 있습니다.

## 📄 라이선스

MIT License

## 🤝 기여하기

1. Fork 프로젝트
2. Feature 브랜치 생성 (`git checkout -b feature/AmazingFeature`)
3. 변경사항 커밋 (`git commit -m 'Add some AmazingFeature'`)
4. 브랜치에 푸시 (`git push origin feature/AmazingFeature`)
5. Pull Request 생성

## 📞 문의

문제나 제안사항이 있으시면 이슈를 생성해주세요.
