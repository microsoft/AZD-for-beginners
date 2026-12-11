# AZD For Beginners에 기여하기

AZD For Beginners 과정에 기여하는 데 관심을 가져 주셔서 감사합니다! 이 문서에서는 기여자를 위한 지침과 정보를 제공합니다.

## 기여 방법

### 문제 보고

버그나 오류를 발견했거나 개선 사항을 제안하고 싶다면 다음을 따르세요.

1. **기존 이슈 확인**: 중복을 피하려면 [기존 이슈](https://github.com/microsoft/azd-for-beginners/issues)를 검색하세요
2. **새 이슈 만들기**: 적절한 이슈 템플릿을 사용하세요
3. **세부 정보 제공**: 재현 단계, 예상 동작, 해당하는 경우 스크린샷을 포함하세요

### 변경 사항 제안

1. **저장소 포크**: 프로젝트를 직접 포크하세요
2. **브랜치 만들기**: 변경 사항을 위한 기능 브랜치를 만드세요
3. **변경 사항 적용**: 코딩 및 문서화 표준을 따르세요
4. **변경 사항 테스트**: 모든 링크가 작동하고 콘텐츠가 올바르게 표시되는지 확인하세요
5. **풀 리퀘스트 제출**: 변경 사항을 명확하게 설명하세요

### 기여 유형

다음과 같은 기여를 환영합니다.

#### 콘텐츠 개선
- 오타, 문법 및 서식 문제 수정
- 기존 문서의 명확성 개선
- 오래된 정보 업데이트
- 누락된 설명 또는 맥락 추가

#### 새 예제
- 실제 배포 시나리오 추가
- 일반적인 사용 사례를 위한 새 AZD 템플릿 만들기
- 추가 코드 샘플 및 연습 문제 제공

#### 번역 지원
- 기존 번역 유지 관리 지원
- 번역 품질 개선
- 새 콘텐츠 번역 추가

#### 버그 보고
- 끊어진 링크 또는 잘못된 코드 예제 보고
- 문서의 불일치 식별
- 접근성 문제 알리기

## 기여 지침

### 문서 표준

- 명확하고 초보자에게 친숙한 언어 사용
- 학습 목표 및 결과 포함
- 예상 출력이 포함된 단계별 지침 제공
- 관련 콘텐츠로 연결되는 탐색 링크 추가
- 일관된 서식 및 Markdown 스타일 사용

### 코드 예제

- 모든 코드 예제가 테스트를 거쳐 작동하는지 확인
- 핵심 개념을 설명하는 주석 포함
- Azure 및 AZD 모범 사례 준수
- 해당하는 경우 예상 출력 제공

### 영어 문서 유효성 검사

저장소 루트에서 기존 개발 요구 사항을 설치하고 다음을 실행하세요.

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s .github/scripts -p "test_*.py"
python .github/scripts/check_links.py
python -m mkdocs build --strict --config-file workshop/mkdocs.yml
```

오프라인 링크 검사기는 영어 Markdown/HTML 경로, 제목, 명시적 앵커 및 비어 있는 링크 자리 표시자를 확인합니다. 생성된 `translations/` 및 `translated_images/`은 물론, 해당 디렉터리를 가리키는 링크도 제외합니다. 외부 웹사이트를 가져오거나 Azure 배포를 검증하지는 않습니다. `--json <report-path>`를 사용하여 별도의 네트워크 검사에 필요한 실패 항목과 외부 URL 목록을 내보내세요. 기술 지침을 변경할 때는 현재 업스트림 명령과 샘플의 사전 요구 사항을 확인하세요. 테스트된 애플리케이션과 설계 청사진을 구분하세요.

### 커밋 메시지

명확하고 설명이 잘 드러나는 커밋 메시지를 사용하세요.
- `docs: fix typo in installation guide`
- `feat: add new container app example`
- `fix: correct broken link in chapter 2`

## 행동 강령

환영하고 포용적인 커뮤니티를 유지하기 위해 [행동 강령](CODE_OF_CONDUCT.md)을 읽고 준수해 주세요.

## 도움 받기

- <strong>질문</strong>: [GitHub 이슈](https://github.com/microsoft/AZD-for-beginners/issues)를 검색하거나 새로 여세요
- <strong>커뮤니티</strong>: [Azure Discord](https://discord.gg/microsoft-azure)에 참여하세요
- <strong>문서</strong>: [Azure Developer CLI 문서](https://learn.microsoft.com/azure/developer/azure-developer-cli/)를 살펴보세요

## 라이선스

이 저장소에 기여하면 귀하의 기여물이 [MIT 라이선스](../../LICENSE)에 따라 라이선스가 부여되는 데 동의하는 것입니다.

---

AZD For Beginners를 커뮤니티를 위한 더 나은 학습 자료로 만드는 데 도움을 주셔서 감사합니다!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->