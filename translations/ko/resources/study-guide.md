# 학습 가이드 - 종합 학습 목표

**학습 경로 탐색**
- **📚 강의 홈**: [초보자를 위한 AZD](../README.md)
- **📖 학습 시작**: [1장: 기초 및 빠른 시작](../README.md#-chapter-1-foundation--quick-start)
- **🎯 진행 상황 추적**: [강의 완료](../README.md#-course-completion--certification)

## 소개

이 종합 학습 가이드는 Azure Developer CLI를 익히는 데 도움이 되도록 체계적인 학습 목표, 핵심 개념, 실습 문제 및 평가 자료를 제공합니다 (azd). 이 가이드를 사용해 진행 상황을 추적하고 모든 필수 주제를 다뤘는지 확인하세요.

## 학습 목표

이 학습 가이드를 완료하면 다음을 할 수 있습니다.
- Azure Developer CLI의 모든 기본 및 고급 개념 숙달
- Azure 애플리케이션을 배포하고 관리하는 실무 능력 개발
- 배포 문제 해결 및 최적화에 대한 자신감 향상
- 프로덕션에 바로 적용할 수 있는 배포 방식 및 보안 고려 사항 이해

## 학습 성과

이 학습 가이드의 모든 섹션을 완료하면 다음을 할 수 있습니다.
- azd를 사용해 전체 애플리케이션 아키텍처 설계, 배포 및 관리
- 포괄적인 모니터링, 보안 및 비용 최적화 전략 구현
- 복잡한 배포 문제를 독립적으로 해결
- 사용자 지정 템플릿을 만들고 azd 커뮤니티에 기여

## 8개 장으로 구성된 학습 구조

다음과 함께 [날짜가 기록된 샘플 검증 기록](../examples/VALIDATION.md) 을 사용하세요
이 가이드의 12월 기준 버전은 **azd 1.40.2**; 이며 Foundry 번들의
**최소 요구 버전인 1.37.0** 은 최신 버전이라는 뜻이 아닙니다. 스모크 테스트는 상태 확인 응답과 같이 실제 실행 중인 서비스에 대한 간단한 점검입니다.
빌드에 성공했다는 사실만으로 서비스가 배포되었거나 작동한다는 점이 입증되지는 않습니다.
빌드 성공만으로 서비스가 배포되거나 작동한다고 볼 수는 없습니다.

다음에서 시작하세요: [로컬 애플리케이션 학습 경로](../examples/README.md#recommended-learning-path).
저장된 API 키나 실제 고객 데이터가 아닌 생성된 입력과 Microsoft Entra ID 인증을 사용하세요.
리테일 스캐폴드와 외부 프로젝트에는 각각 별도의 구현, 패키지 네트워크 및 배포 제한이 있습니다.
기록된 증거를 참고해 실습을 선택하고, 모든 예제가 수정 없이 바로 실행된다고 가정하지 마세요.
모든 예제가 수정 없이 바로 실행될 수 있다고 가정하지 말고 기록된 증거를 바탕으로 실습을 선택하세요.
바로 실행할 수 있다고 가정하지 마세요.

### 1장: 기초 및 빠른 시작 (1주 차)
**소요 시간**: 첫 배포를 포함해 75~120분 | <strong>난이도</strong>: ⭐

#### 학습 목표
- Azure Developer CLI의 핵심 개념과 용어 이해
- 개발 플랫폼에 AZD를 성공적으로 설치하고 구성
- 기존 템플릿을 사용해 첫 애플리케이션 배포
- AZD 명령줄 인터페이스를 효과적으로 탐색

#### 숙지해야 할 핵심 개념
- AZD 프로젝트 구조 및 구성 요소 (azure.yaml, infra/, src/)
- 템플릿 기반 배포 워크플로
- 환경 구성 기초
- 리소스 그룹 및 구독 관리

#### 실습 과제
1. **설치 확인**: AZD를 설치하고 다음 명령으로 확인 `azd version`
2. **첫 배포**: 배포 [로컬 Flask API](../../../examples/container-app/simple-flask-api) 의 상태 및 CRUD 응답을 확인하세요. 보관된 todo 템플릿으로 시작하지 마세요.
3. **환경 설정**: 첫 환경 변수 구성
4. **리소스 탐색**: Azure Portal에서 배포된 리소스 탐색
5. **개발 환경**: 다음을 확인하세요 `azd version` 에서 [개발 컨테이너](../docs/chapter-01-foundation/dev-containers.md); 이미지 빌드 성공과 컨테이너 생성 후 설정 및 대화형 시작을 구분하세요.
6. **정리 확인**: 선택한 환경의 내용을 검토하고 리소스가 삭제되는지 확인하세요. 재사용 중인 프로젝트를 자동으로 제거하거나 삭제하지 마세요. `azd down` 평가 질문

#### AZD 프로젝트의 핵심 구성 요소는 무엇인가요?
- 템플릿에서 새 프로젝트를 초기화하려면 어떻게 하나요?
- 다음의 차이점은 무엇인가요?
- 와 `azd up` AZD에서 여러 환경을 어떻게 관리하나요? `azd deploy`?
- 2장: AI 우선 개발

---

### 2주 차 (소요 시간)
**워크숍 포함 4~5시간**: 난이도 | **학습 목표**: ⭐⭐

#### Microsoft Foundry 서비스를 AZD 워크플로와 통합
- GA 사용
- 번들을 사용해 AZD 1.37.0 이상에서 호스팅 에이전트 개발 `microsoft.foundry` AI 기반 애플리케이션 배포 및 구성
- RAG 이해
- 검색 증강 생성 (구현 패턴) AI 모델 배포 및 확장 관리
- 숙지해야 할 핵심 개념

#### Microsoft Foundry Models 서비스 통합 및 API 관리
- AI Search 구성 및 벡터 인덱싱
- 모델 배포 전략 및 용량 계획
- AI 애플리케이션 모니터링 및 성능 최적화
- 로컬 Agent Inspector와 클라우드 추적, 소스 코드 배포, 버전 관리되는 평가 자산의 차이
- 실습 과제

#### 비밀번호 없는 채팅
1. **다음을 따라**: 로컬 채팅 CLI [전용 리소스를 프로비저닝하고 합성 응답 및 대화 기록을 확인하세요.](../../../examples/azure-openai-chat) 선택적 RAG 프로젝트
2. **다음을 검토하세요:**: Search + OpenAI 배포 계획 [생성된 문서를 인덱싱하기 전에 검토하세요. 백엔드 이미지 빌드만으로 전체 애플리케이션이 인증되는 것은 아닙니다.](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) 모델 구성
3. **용도가 서로 다른 여러 AI 모델 설정**: AI 모니터링
4. **AI 워크로드에 Application Insights 구현**: GA 호스팅 에이전트
5. **다음을 따르세요:**: 호스팅 에이전트 안내 [; 로컬 및 클라우드 응답을 비교하고 평가 결과를 검토하며 정리 작업의 담당자를 확인하세요.](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)평가 질문

#### AZD 템플릿에서 Microsoft Foundry Models 서비스를 어떻게 구성하나요?
- RAG 아키텍처의 핵심 구성 요소는 무엇인가요?
- AI 모델 용량 및 확장을 어떻게 관리하나요?
- AI 애플리케이션에 중요한 모니터링 지표는 무엇인가요?
- 어떤 확장이 포함되어 있나요?
- 그리고 평가는 왜 별도로 설치하나요? `microsoft.foundry`로컬 에이전트 테스트에서도 Azure 모델 요금이 발생하는 이유는 무엇인가요?
- 기존 Foundry 프로젝트를 재사용할 때 무엇이 남나요?
- 로컬 채팅 CLI가 작동한다고 해서 호스팅 에이전트나 RAG 애플리케이션이 배포되었다고 볼 수 없는 이유는 무엇인가요? `azd down` 3장: 구성 및 인증
- 3주 차

---

### 소요 시간 (통합 실습 포함 90~150분)
<strong>난이도</strong>: 학습 목표 | **환경 구성 및 관리 전략 숙달**: ⭐⭐

#### 보안 인증 패턴 및 관리 ID 구현
- 적절한 명명 규칙으로 리소스 구성
- 다중 환경 배포 구성
- 개발, 스테이징, 프로덕션
- 숙지해야 할 핵심 개념 (환경 계층 및 구성 우선순위)

#### 관리 ID 및 서비스 주체 인증
- 비밀 관리에 Key Vault 통합
- 환경별 매개 변수 관리
- 실습 과제
- 다중 환경 설정

#### 개발, 스테이징 및 프로덕션 환경 구성
1. **보안 구성**: 관리 ID 인증 구현
2. **비밀 관리**: 민감한 데이터에 Azure Key Vault 통합
3. **매개 변수 관리**: 환경별 구성 만들기
4. **평가 질문**: AZD에서 서로 다른 환경을 어떻게 구성하나요?

#### 서비스 주체보다 관리 ID를 사용할 때의 장점은 무엇인가요?
- 애플리케이션 비밀을 안전하게 관리하려면 어떻게 해야 하나요?
- AZD의 구성 계층 구조는 무엇인가요?
- 4장: 코드형 인프라 및 배포
- 4~5주 차

---

### 소요 시간 (읽기에 2~3시간; 배포 시간은 추가로 확보하세요)
<strong>난이도</strong>: 학습 목표 | **Bicep 인프라 템플릿 생성 및 사용자 지정**: ⭐⭐⭐

#### 고급 배포 패턴 및 워크플로 구현
- 리소스 프로비저닝 전략 이해
- 확장 가능한 다중 서비스 아키텍처 설계
- Azure Container Apps와 AZD를 사용해 컨테이너화된 애플리케이션 배포
- 숙지해야 할 핵심 개념

- Bicep 템플릿 구조 및 모범 사례


#### 리소스 종속성 및 배포 순서
- 매개 변수 파일 및 템플릿 모듈화
- 사용자 지정 후크 및 배포 자동화
- 컨테이너 앱 배포 패턴
- 빠른 시작, 프로덕션, 마이크로서비스
- 실습 과제 (사용자 지정 템플릿 만들기)

#### 다중 서비스 애플리케이션 템플릿 구축
1. **Bicep 숙달**: 모듈식 재사용 가능 인프라 구성 요소 만들기
2. **배포 자동화**: 배포 전
3. **배포 후 후크 구현**: 아키텍처 설계/복잡한 마이크로서비스 아키텍처 배포
4. **컨테이너 앱 배포**: 배포
5. **Simple Flask API**: 및 [Microservices Architecture](../../../examples/container-app/simple-flask-api) 예제를 AZD로 사용 [평가 질문](../../../examples/container-app/microservices) AZD용 사용자 지정 Bicep 템플릿은 어떻게 만드나요?

#### 인프라 코드를 구성하는 모범 사례는 무엇인가요?
- 템플릿에서 리소스 종속성을 어떻게 처리하나요?
- 무중단 업데이트를 지원하는 배포 패턴은 무엇인가요?
- 5장: 다중 에이전트 AI 솔루션
- 6~7주 차

---

### 소요 시간 (2~3시간)
<strong>난이도</strong>: 학습 목표 | **다중 에이전트 AI 아키텍처 설계 및 구현**: ⭐⭐⭐⭐

#### 에이전트 간 조정 및 통신 오케스트레이션
- 프로덕션에 앞서 필요한 구현 및 모니터링 작업 파악
- 에이전트 전문화 및 워크플로 패턴 이해
- 다중 에이전트 솔루션의 일부로 컨테이너화된 마이크로서비스 통합
- 숙지해야 할 핵심 개념
- 다중 에이전트 아키텍처 패턴 및 설계 원칙

#### 에이전트 통신 프로토콜 및 데이터 흐름
- AI 에이전트의 부하 분산 및 확장 전략
- 다중 에이전트 시스템의 프로덕션 모니터링
- 컨테이너화된 환경의 서비스 간 통신
- 실습 과제
- 리테일 아키텍처 검토

#### 리테일 청사진을 분석하고 배포 전에 구현해야 하는 애플리케이션 구성 요소를 파악하세요.
1. **에이전트 설계**: Customer 및 Inventory 에이전트의 동작을 구현 작업으로 명세하세요. 리테일 컨테이너에는 에이전트 코드가 없습니다.
2. **아키텍처 확장**: 제공된다고 가정하지 말고 부하 분산 및 장애 조치 테스트를 작성하세요.
3. **프로덕션 모니터링**: 모니터링 및 경고 요구 사항을 정의하세요. Application Insights 프로비저닝만으로 애플리케이션이 계측되는 것은 아닙니다.
4. **마이크로서비스 통합**: 확장
5. **Microservices Architecture**: 예제를 에이전트 기반 워크플로를 지원하도록 [확장](../../../examples/container-app/microservices) 선택적 모델 스모크 테스트
6. **리테일의 다음 항목을 검토하세요:**: 합성 추론 검사기 [별도로 승인된 프로비저닝 후 실행하세요. 네 가지 배포가 모두 필요하며, 모델 추론은 에이전트 종단 간 테스트가 아닙니다.](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) 평가 질문

#### 효과적인 다중 에이전트 통신 패턴을 어떻게 설계하나요?
- AI 에이전트 워크로드를 확장할 때 고려해야 할 핵심 사항은 무엇인가요?
- 다중 에이전트 AI 시스템을 어떻게 모니터링하고 디버깅하나요?
- AI 에이전트의 안정성을 보장하는 프로덕션 패턴은 무엇인가요?
- 6장: 배포 전 검증 및 계획

---

### 8주 차 (소요 시간)
**읽기에 2~4시간; 실습 조정 시간을 추가로 확보하세요**: 난이도 | **학습 목표**: ⭐⭐

#### 포괄적인 용량 계획 및 리소스 검증 수행
- 비용 효율적인 최적의 Azure SKU 선택
- 자동화된 사전 점검 및 검증 구현
- 비용 최적화 전략을 적용해 배포 계획 수립
- 숙지해야 할 핵심 개념

#### Azure 리소스 할당량 및 용량 제한
- SKU 선택 기준 및 비용 최적화
- 자동화된 검증 스크립트 및 테스트
- 배포 계획 및 위험 평가
- 실습 과제

#### 용량 분석
1. **애플리케이션의 리소스 요구 사항 분석**: SKU 최적화
2. **비용 효율적인 서비스 계층 비교 및 선택**: 검증 자동화
3. **배포 전 점검 스크립트 구현**: 비용 계획
4. **배포 비용 추산 및 예산 작성**: 평가 질문

#### 배포 전에 Azure 용량을 어떻게 검증하나요?
- SKU 선택 결정에 영향을 주는 요소는 무엇인가요?
- 배포 전 검증을 어떻게 자동화하나요?
- 배포 비용을 최적화하는 데 도움이 되는 전략은 무엇인가요?
- ARM 검증과 사용 가능한 모델 할당량 확인을 통과했는데도 서비스가 프로비저닝을 거부할 수 있는 이유는 무엇인가요?
- Azure에서 용량 부족이 아닌 계정 수준의 프로비저닝 제한을 보고할 때 어떻게 해야 하나요?
- 7장: 문제 해결 및 디버깅

---

### 9주 차 (소요 시간)
**1~1.5시간**: 난이도 | **학습 목표**: ⭐⭐

#### AZD 배포의 체계적인 디버깅 접근 방식 개발
- 일반적인 배포 및 구성 문제 해결
- AI 관련 문제 및 성능 문제 디버깅
- 문제를 사전에 감지하기 위한 모니터링 및 경고 구현
- 숙지해야 할 핵심 개념

#### 진단 기법 및 로깅 전략
- 일반적인 실패 패턴과 해결 방법
- 성능 모니터링 및 최적화
- 인시던트 대응 및 복구 절차
- 실습 과제

#### 진단 기술
1. **일부러 고장 낸 배포로 연습**: 로그 분석
2. **Azure Monitor와 Application Insights를 효과적으로 사용**: 성능 튜닝
3. **성능이 느린 애플리케이션 최적화**: 복구 절차
4. **백업 및 재해 복구 구현**: 안전한 장애 처리
5. **비공개 진단 정보를 가리고, 서비스 측 프로비저닝 제한이 발생하면 ID, 지역 또는 API를 바꿔 우회하지 말고 작업을 중단한 뒤 Azure 지원에 문의하세요.**: 평가 질문

#### 가장 흔한 AZD 배포 실패는 무엇인가요?
- 인증 및 권한 문제를 어떻게 디버깅하나요?
- 프로덕션 문제를 예방하는 데 도움이 되는 모니터링 전략은 무엇인가요?
- Azure에서 애플리케이션 성능을 어떻게 최적화하나요?
- 8장: 프로덕션 및 엔터프라이즈 패턴

---

### 10~11주 차 (소요 시간)
**2~3시간**: 난이도 | **학습 목표**: ⭐⭐⭐⭐

#### 엔터프라이즈급 배포 전략 구현
- 보안 패턴 및 규정 준수 프레임워크 설계
- 모니터링, 거버넌스 및 비용 관리 체계 수립
- 확장 가능한 CI
- AZD 통합 CD 파이프라인/프로덕션 컨테이너 앱 배포 모범 사례 적용
- 보안, 모니터링, 비용, CI (CD/숙지해야 할 핵심 개념)

#### 엔터프라이즈 보안 및 규정 준수 요구 사항
- 거버넌스 프레임워크 및 정책 구현
- 고급 모니터링 및 비용 관리
- CI
- CD 통합 및 자동화된 배포 파이프라인/컨테이너화된 워크로드를 위한 블루-그린 및 카나리 배포 전략
- 실습 과제

#### 엔터프라이즈 보안
1. **포괄적인 보안 패턴 구현**: 거버넌스 프레임워크
2. **Azure Policy 및 리소스 관리 설정**: 고급 모니터링
3. **대시보드 및 자동 경고 만들기**: CI
4. **CD 통합/자동화된 배포 파이프라인 구축**: 자동화된 배포 파이프라인 구축
5. **프로덕션 Container Apps**: 다음에 보안, 모니터링 및 비용 최적화를 적용하세요: [마이크로서비스 아키텍처](../../../examples/container-app/microservices) 예제

#### 평가 질문
- AZD 배포에 엔터프라이즈 보안을 어떻게 구현하나요?
- 규정 준수와 비용 관리를 보장하는 거버넌스 패턴은 무엇인가요?
- 프로덕션 시스템을 위한 확장 가능한 모니터링은 어떻게 설계하나요?
- 어떤 CI/CD 패턴이 AZD 워크플로에 가장 적합한가요?

#### 학습 목표
- Azure Developer CLI의 기본 사항과 핵심 개념을 이해합니다
- 개발 환경에 azd를 성공적으로 설치하고 구성합니다
- 기존 템플릿을 사용해 첫 배포를 완료합니다
- azd 프로젝트 구조를 살펴보고 주요 구성 요소를 이해합니다

#### 숙지해야 할 주요 개념
- 템플릿, 환경 및 서비스
- azure.yaml 구성 구조
- 기본 azd 명령 (init, up, down, deploy)
- IaC(Infrastructure as Code) 원칙
- Azure 인증 및 권한 부여

#### 실습 과제

**실습 1.1: 설치 및 설정**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**실습 1.2: 첫 배포**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**실습 1.3: 프로젝트 구조 분석**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### 자기 평가 질문
1. azd 아키텍처의 세 가지 핵심 개념은 무엇인가요?
2. azure.yaml 파일의 목적은 무엇인가요?
3. 환경은 서로 다른 배포 대상을 관리하는 데 어떻게 도움이 되나요?
4. azd에서 사용할 수 있는 인증 방법은 무엇인가요?
5. 처음으로 `azd up` 를 실행하면 어떤 일이 발생하나요?

---

## 진행 상황 추적 및 평가 프레임워크
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**실습 2.2: 고급 구성**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**실습 2.3: 보안 구성**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### 자기 평가 질문
1. azd는 환경 변수의 우선순위를 어떻게 처리하나요?
2. 배포 후크란 무엇이며 언제 사용해야 하나요?
3. 환경별로 다른 SKU를 어떻게 구성하나요?
4. 인증 방식에 따라 보안에 미치는 영향은 무엇인가요?
5. 비밀 및 민감한 구성 데이터를 어떻게 관리하나요?

### 모듈 3: 배포 및 프로비저닝 (4주 차)

#### 학습 목표
- 배포 워크플로와 모범 사례를 숙달합니다
- Bicep 템플릿을 사용한 IaC를 이해합니다
- 복잡한 다중 서비스 아키텍처를 구현합니다
- 배포 성능과 안정성을 최적화합니다

#### 숙지해야 할 주요 개념
- Bicep 템플릿 구조 및 모듈
- 리소스 종속성 및 순서 지정
- 배포 전략 (블루-그린, 롤링 업데이트)
- 다중 지역 배포
- 데이터베이스 마이그레이션 및 데이터 관리

#### 실습 과제

**실습 3.1: 사용자 지정 인프라**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**실습 3.2: 다중 서비스 애플리케이션**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**실습 3.3: 데이터베이스 통합**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### 자기 평가 질문
1. ARM 템플릿 대신 Bicep을 사용하면 어떤 장점이 있나요?
2. azd 배포에서 데이터베이스 마이그레이션을 어떻게 처리하나요?
3. 다운타임 없는 배포를 위한 전략에는 어떤 것이 있나요?
4. 서비스 간 종속성을 어떻게 관리하나요?
5. 다중 지역 배포 시 고려 사항은 무엇인가요?

### 모듈 4: 배포 전 검증 (5주 차)

#### 학습 목표
- 포괄적인 배포 전 검사를 구현합니다
- 용량 계획 및 리소스 검증을 숙달합니다
- SKU 선택 및 비용 최적화를 이해합니다
- 자동화된 검증 파이프라인을 구축합니다

#### 숙지해야 할 주요 개념
- Azure 리소스 할당량 및 제한
- SKU 선택 기준 및 비용 영향
- 자동화된 검증 스크립트 및 도구
- 용량 계획 방법론
- 성능 테스트 및 최적화

#### 실습 과제

**실습 4.1: 용량 계획**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**실습 4.2: 사전 점검 검증**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**실습 4.3: SKU 최적화**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### 자기 평가 질문
1. SKU 선택 결정에 영향을 미치는 요인은 무엇인가요?
2. 배포 전에 Azure 리소스 가용성을 어떻게 검증하나요?
3. 사전 점검 시스템의 핵심 구성 요소는 무엇인가요?
4. 배포 비용을 어떻게 추산하고 제어하나요?
5. 용량 계획에 필수적인 모니터링은 무엇인가요?

### 모듈 5: 문제 해결 및 디버깅 (6주 차)

#### 학습 목표
- 체계적인 문제 해결 방법론을 숙달합니다
- 복잡한 배포 문제를 디버깅하는 전문성을 기릅니다
- 포괄적인 모니터링 및 경고를 구현합니다
- 인시던트 대응 및 복구 절차를 구축합니다

#### 숙지해야 할 주요 개념
- 일반적인 배포 실패 패턴
- 로그 분석 및 상관관계 기법
- 성능 모니터링 및 최적화
- 보안 인시던트 탐지 및 대응
- 재해 복구 및 비즈니스 연속성

#### 실습 과제

**실습 5.1: 문제 해결 시나리오**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**실습 5.2: 모니터링 구현**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**실습 5.3: 인시던트 대응**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### 자기 평가 질문
1. azd 배포 문제 해결을 위한 체계적인 접근 방식은 무엇인가요?
2. 여러 서비스와 리소스의 로그 간 상관관계를 어떻게 파악하나요?
3. 문제를 조기에 탐지하는 데 가장 중요한 모니터링 지표는 무엇인가요?
4. 효과적인 재해 복구 절차를 어떻게 구현하나요?
5. 인시던트 대응 계획의 핵심 구성 요소는 무엇인가요?

### 모듈 6: 고급 주제 및 모범 사례 (7~8주 차)

#### 학습 목표
- 엔터프라이즈급 배포 패턴을 구현합니다
- CI/CD 통합 및 자동화를 숙달합니다
- 사용자 지정 템플릿을 개발하고 커뮤니티에 기여합니다
- 고급 보안 및 규정 준수 요구 사항을 이해합니다

#### 숙지해야 할 주요 개념
- CI/CD 파이프라인 통합 패턴
- 사용자 지정 템플릿 개발 및 배포
- 엔터프라이즈 거버넌스 및 규정 준수
- 고급 네트워킹 및 보안 구성
- 성능 최적화 및 비용 관리

#### 실습 과제

**실습 6.1: CI/CD 통합**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**실습 6.2: 사용자 지정 템플릿 개발**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**실습 6.3: 엔터프라이즈 구현**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### 자기 평가 질문
1. 기존 CI/CD 워크플로에 azd를 어떻게 통합하나요?
2. 사용자 지정 템플릿을 개발할 때 고려해야 할 주요 사항은 무엇인가요?
3. azd 배포에서 거버넌스와 규정 준수를 어떻게 구현하나요?
4. 엔터프라이즈 규모 배포의 모범 사례는 무엇인가요?
5. azd 커뮤니티에 효과적으로 기여하려면 어떻게 해야 하나요?

## 실습 프로젝트

### 프로젝트 1: 개인 포트폴리오 웹사이트
<strong>난이도</strong>: 초급  
<strong>기간</strong>: 1~2주

다음을 사용하여 개인 포트폴리오 웹사이트를 구축하고 배포합니다:
- Azure Storage의 정적 웹사이트 호스팅
- 사용자 지정 도메인 구성
- 전 세계 성능 향상을 위한 CDN 통합
- 자동화된 배포 파이프라인

<strong>제출물</strong>:
- Azure에 배포된 작동하는 웹사이트
- 포트폴리오 배포용 사용자 지정 azd 템플릿
- 배포 프로세스 문서
- 비용 분석 및 최적화 권장 사항

### 프로젝트 2: 작업 관리 애플리케이션
<strong>난이도</strong>: 중급  
<strong>기간</strong>: 2~3주

다음 기능을 갖춘 풀스택 작업 관리 애플리케이션을 만듭니다:
- App Service에 배포된 React 프런트엔드
- 인증 기능을 갖춘 Node.js API 백엔드
- 마이그레이션 기능을 갖춘 PostgreSQL 데이터베이스
- Application Insights 모니터링

<strong>제출물</strong>:
- 사용자 인증 기능을 갖춘 완전한 애플리케이션
- 데이터베이스 스키마 및 마이그레이션 스크립트
- 모니터링 대시보드 및 경고 규칙
- 다중 환경 배포 구성

### 프로젝트 3: 마이크로서비스 전자상거래 플랫폼
<strong>난이도</strong>: 고급  
<strong>기간</strong>: 4~6주

마이크로서비스 기반 전자상거래 플랫폼을 설계하고 구현합니다:
- 여러 API 서비스 (카탈로그, 주문, 결제, 사용자)
- Service Bus를 사용한 메시지 큐 통합
- 성능 최적화를 위한 Redis 캐시
- 포괄적인 로깅 및 모니터링

**참조 예제**: 참조: [마이크로서비스 아키텍처](../../../examples/container-app/microservices) 2개 서비스로 구성된 학습용 샘플과 배포 가이드입니다. 큐, 영구 저장소, 인증, 결제 처리 및 프로덕션 강화는 별도의 프로젝트 작업으로 다룹니다.

<strong>제출물</strong>:
- 완전한 마이크로서비스 아키텍처
- 서비스 간 통신 패턴
- 성능 테스트 및 최적화
- 프로덕션 준비가 완료된 보안 구현

## 평가 및 인증

### 지식 점검

각 모듈을 마친 후 다음 평가를 완료하세요:

**모듈 1 평가**: 기본 개념 및 설치
- 핵심 개념에 관한 객관식 문제
- 실제 설치 및 구성 과제
- 간단한 배포 실습

**모듈 2 평가**: 구성 및 환경
- 환경 관리 시나리오
- 구성 문제 해결 연습
- 보안 구성 구현

**모듈 3 평가**: 배포 및 프로비저닝
- 인프라 설계 과제
- 다중 서비스 배포 시나리오
- 성능 최적화 연습

**모듈 4 평가**: 배포 전 검증
- 용량 계획 사례 연구
- 비용 최적화 시나리오
- 검증 파이프라인 구현

**모듈 5 평가**: 문제 해결 및 디버깅
- 문제 진단 연습
- 모니터링 구현 과제
- 인시던트 대응 시뮬레이션

**모듈 6 평가**: 고급 주제
- CI/CD 파이프라인 설계
- 사용자 지정 템플릿 개발
- 엔터프라이즈 아키텍처 시나리오

### 최종 캡스톤 프로젝트

모든 개념을 숙달했음을 보여 주는 완전한 솔루션을 설계하고 구현합니다:

**요구 사항**:
- 다중 계층 애플리케이션 아키텍처
- 여러 배포 환경
- 포괄적인 모니터링 및 경고
- 보안 및 규정 준수 구현
- 비용 최적화 및 성능 조정
- 완전한 문서 및 운영 절차서

**평가 기준**:
- 기술 구현 품질
- 문서 완성도
- 보안 및 모범 사례 준수
- 성능 및 비용 최적화
- 문제 해결 및 모니터링 효과

## 학습 자료 및 참고 자료

### 공식 문서
- [Azure Developer CLI 문서](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep 문서](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure 아키텍처 센터](https://learn.microsoft.com/en-us/azure/architecture/)

### 커뮤니티 자료
- [AZD 템플릿 갤러리](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub 조직](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub 리포지토리](https://github.com/Azure/azure-dev)

### 실습 환경
- [Azure 무료 계정](https://azure.microsoft.com/free/)
- [Azure DevOps 무료 계층](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### 추가 도구
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools 확장 팩](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## 학습 일정 권장 사항

### 전일제 학습 (8주)
- **1~2주 차**: 모듈 1~2 (시작하기, 구성)
- **3~4주 차**: 모듈 3~4 (배포, 배포 전 준비)
- **5~6주 차**: 모듈 5~6 (문제 해결, 고급 주제)
- **7~8주 차**: 실습 프로젝트 및 최종 평가

### 시간제 학습 (16주)
- **1~4주 차**: 모듈 1 (시작하기)
- **5~7주 차**: 모듈 2 (구성 및 환경)
- **8~10주 차**: 모듈 3 (배포 및 프로비저닝)
- **11~12주 차**: 모듈 4 (배포 전 검증)
- **13~14주 차**: 모듈 5 (문제 해결 및 디버깅)
- **15~16주 차**: 모듈 6 (고급 주제 및 평가)

---

## 진행 상황 추적 및 평가 프레임워크

### 장 완료 체크리스트

측정 가능한 다음 성과를 기준으로 각 장의 진행 상황을 추적하세요:

#### 📚 1장: 기초 및 빠른 시작
- [ ] **설치 완료**: 플랫폼에 AZD를 설치하고 확인함
- [ ] **첫 배포**: todo-nodejs-mongo 템플릿을 성공적으로 배포함
- [ ] **환경 설정**: 첫 환경 변수를 구성함
- [ ] **리소스 탐색**: Azure Portal에서 배포된 리소스를 살펴봄
- [ ] **명령 숙달**: 기본 AZD 명령을 편하게 사용함

#### 🤖 2장: AI 우선 개발  
- [ ] **AI 템플릿 배포**: azure-search-openai-demo를 성공적으로 배포함
- [ ] **RAG 구현**: 문서 인덱싱 및 검색을 구성함
- [ ] **모델 구성**: 용도가 서로 다른 여러 AI 모델을 설정함
- [ ] **AI 모니터링**: AI 워크로드에 Application Insights를 구현함
- [ ] **성능 최적화**: AI 애플리케이션 성능을 조정함

#### ⚙️ 3장: 구성 및 인증
- [ ] **다중 환경 설정**: dev, staging, prod 환경을 구성함
- [ ] **보안 구현**: 관리 ID 인증을 설정함
- [ ] **비밀 관리**: 민감한 데이터에 Azure Key Vault를 통합함
- [ ] **매개 변수 관리**: 환경별 구성을 생성함
- [ ] **인증 숙달**: 안전한 액세스 패턴을 구현함

#### 🏗️ 4장: IaC 및 배포
- [ ] **사용자 지정 템플릿 생성**: 다중 서비스 애플리케이션 템플릿을 구축함
- [ ] **Bicep 숙달**: 모듈식 재사용 가능 인프라 구성 요소를 생성함
- [ ] **배포 자동화**: 배포 전/배포 후 후크를 구현함
- [ ] **아키텍처 설계**: 복잡한 마이크로서비스 아키텍처를 배포함
- [ ] **템플릿 최적화**: 성능 및 비용 측면에서 템플릿을 최적화함

#### 🎯 5장: 다중 에이전트 AI 솔루션
- [ ] **소매 아키텍처 검토**: 누락된 애플리케이션 구성 요소를 식별하고 구현 및 검증 계획을 수립함
- [ ] **에이전트 사용자 지정**: Customer 및 Inventory 에이전트의 동작을 수정함
- [ ] **아키텍처 확장**: 로드 밸런싱 및 자동 크기 조정을 구현함
- [ ] **프로덕션 모니터링**: 포괄적인 모니터링 및 경고를 설정함
- [ ] **성능 조정**: 다중 에이전트 시스템 성능을 최적화함

#### 🔍 6장: 배포 전 검증 및 계획
- [ ] **용량 분석**: 애플리케이션의 리소스 요구 사항 분석
- [ ] **SKU 최적화**: 비용 효율적인 서비스 계층 선택
- [ ] **검증 자동화**: 배포 전 검사 스크립트 구현
- [ ] **비용 계획**: 배포 비용 추정치 및 예산 작성
- [ ] **위험 평가**: 배포 위험 식별 및 완화

#### 🚨 7장: 문제 해결 및 디버깅
- [ ] **진단 기술**: 의도적으로 오류를 넣은 배포를 성공적으로 디버깅
- [ ] **로그 분석**: Azure Monitor 및 Application Insights를 효과적으로 사용
- [ ] **성능 튜닝**: 성능이 저하된 애플리케이션 최적화
- [ ] **복구 절차**: 백업 및 재해 복구 구현
- [ ] **모니터링 설정**: 사전 예방적 모니터링 및 경고 구성

#### 🏢 8장: 프로덕션 및 엔터프라이즈 패턴
- [ ] **엔터프라이즈 보안**: 포괄적인 보안 패턴 구현
- [ ] **거버넌스 프레임워크**: Azure Policy 및 리소스 관리 설정
- [ ] **고급 모니터링**: 대시보드 및 자동 경고 생성
- [ ] **CI/CD 통합**: 자동화된 배포 파이프라인 구축
- [ ] **규정 준수 구현**: 엔터프라이즈 규정 준수 요구 사항 충족

### 학습 일정 및 주요 목표

#### 1~2주 차: 기반 다지기
- **주요 목표**: AZD를 사용해 첫 AI 애플리케이션 배포
- <strong>검증</strong>: 공개 URL을 통해 액세스할 수 있는 작동하는 애플리케이션
- <strong>기술</strong>: 기본 AZD 워크플로 및 AI 서비스 통합

#### 3~4주 차: 구성 완벽히 익히기
- **주요 목표**: 보안 인증을 적용한 다중 환경 배포
- <strong>검증</strong>: 동일한 애플리케이션을 개발 환경에 배포/스테이징 환경/프로덕션 환경
- <strong>기술</strong>: 환경 관리 및 보안 구현

#### 5~6주 차: 인프라 전문성 쌓기
- **주요 목표**: 복잡한 다중 서비스 애플리케이션을 위한 사용자 지정 템플릿
- <strong>검증</strong>: 다른 팀원이 재사용 가능한 템플릿을 배포
- <strong>기술</strong>: Bicep 숙련도 및 인프라 자동화

#### 7~8주 차: 고급 AI 구현
- **주요 목표**: 프로덕션 준비가 완료된 다중 에이전트 AI 솔루션
- <strong>검증</strong>: 모니터링을 통해 실제 워크로드를 처리하는 시스템
- <strong>기술</strong>: 다중 에이전트 오케스트레이션 및 성능 최적화

#### 9~10주 차: 프로덕션 준비
- **주요 목표**: 완전한 규정 준수를 갖춘 엔터프라이즈급 배포
- <strong>검증</strong>: 보안 검토 및 비용 최적화 감사를 통과
- <strong>기술</strong>: 거버넌스, 모니터링 및 CI/CD 통합

### 평가 및 인증

#### 지식 검증 방법
1. **실습 배포**: 각 장의 작동하는 애플리케이션
2. **코드 리뷰**: 템플릿 및 구성 품질 평가
3. **문제 해결**: 문제 해결 시나리오 및 솔루션
4. **동료 교육**: 다른 학습자에게 개념 설명
5. **커뮤니티 기여**: 템플릿 또는 개선 사항 공유

#### 전문성 개발 성과
- **포트폴리오 프로젝트**: 학습용 배포 및 아키텍처 실습. 프로덕션 준비를 위해서는 별도의 구현과 검토가 필요합니다
- **기술 역량**: 업계 표준 AZD 및 AI 배포 전문성
- **문제 해결 능력**: 독립적인 문제 해결 및 최적화
- **커뮤니티 내 인정**: Azure 개발자 커뮤니티에 적극적으로 참여
- **경력 발전**: 클라우드 및 AI 직무에 직접 적용할 수 있는 기술

#### 성공 지표
- **배포 성공률**: >배포 성공률 95%
- **문제 해결 시간**: <일반적인 문제는 30분
- **성능 최적화**: 비용 및 성능의 개선을 입증할 수 있음
- **보안 검토**: 조직의 요구 사항을 기준으로 통제 항목과 남은 격차를 문서화합니다. 과정을 완료해도 규정 준수 인증을 받는 것은 아닙니다
- **지식 이전**: 다른 개발자를 멘토링할 수 있는 능력

### 지속적인 학습 및 커뮤니티 참여

#### 최신 정보 유지
- **Azure 업데이트**: Azure Developer CLI 릴리스 노트 확인
- **커뮤니티 행사**: Azure 및 AI 개발자 행사에 참여
- <strong>문서</strong>: 커뮤니티 문서 및 예제에 기여
- **피드백 루프**: 과정 콘텐츠 및 Azure 서비스에 대한 피드백 제공

#### 경력 개발
- **전문가 네트워크**: Azure 및 AI 전문가와 교류
- **발표 기회**: 컨퍼런스 또는 밋업에서 배운 내용 발표
- **오픈 소스 기여**: AZD 템플릿 및 도구에 기여
- <strong>멘토링</strong>: 다른 개발자가 AZD 학습 여정을 이어가도록 안내

---

**장 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../README.md)
- **📖 학습 시작**: [1장: 기초 및 빠른 시작](../README.md#-chapter-1-foundation--quick-start)
- **🎯 진행 상황 추적**: 포괄적인 8장 학습 과정을 통해 진척도를 추적하세요
- **🤝 커뮤니티**: [Azure Discord](https://discord.gg/microsoft-azure) 에서 지원과 토론을 확인하세요

**학습 진행 상황 추적**: 이 체계적인 가이드를 따라 단계적이고 실용적인 학습을 통해 Azure Developer CLI를 익히고, 측정 가능한 성과와 전문성 개발의 이점을 얻으세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->