# Homepage Autonomous Agent Skills

CODEX, Claude Code, ANTIGRAPTY에서 사용할 수 있는 성과 중심 홈페이지 제작 자동화 스킬 모음입니다.

이 저장소의 목표는 사용자가 제공한 비즈니스 정보나 홈페이지 설계서를 바탕으로 다음 과정을 에이전트가 자율적으로 진행하게 만드는 것입니다.

1. 홈페이지 설계 정보 해석
2. 부족한 정보의 기본값 보완
3. 11개 섹션 단일 페이지 구조 설계
4. HTML/CSS/JS 또는 프로젝트 코드 생성
5. 검증 하네스 구성
6. 최대 3회 자동 수정 루프
7. 최종 검증 보고서 작성
8. 확장 제안 또는 확장 적용

## 포함된 스킬

| 폴더 | 대상 |
|---|---|
| `skills/codex-homepage-skill` | CODEX 계열 코딩 에이전트 |
| `skills/claude-code-homepage-skill` | Claude Code |
| `skills/antigrapty-homepage-skill` | ANTIGRAPTY 또는 범용 에이전트형 개발 도구 |

## 바로 쓰는 방법

각 도구에 맞는 폴더로 이동한 뒤 `SKILL.md`의 내용을 시스템 지침, 프로젝트 지침, 커스텀 명령어, 또는 에이전트 프롬프트로 등록하세요.

각 폴더에는 다음 파일이 들어 있습니다.

- `README.md`: 사용 방법
- `SKILL.md`: 핵심 스킬 지침
- `START_PROMPT.md`: 바로 붙여 넣어 실행하는 시작 프롬프트
- `DEFAULTS.md`: 정보 부족 시 기본값
- `VALIDATION_HARNESS.md`: 검증 루프와 하네스
- `skill.json`: 메타데이터
- `examples/input_homepage_brief.md`: 입력 예시
- `checklists/final_verification.md`: 최종 검증 체크리스트

## 저장소 검증

```bash
python scripts/validate_repository.py
```

검증 항목:

- 3개 스킬 폴더 존재
- 필수 문서 존재
- `skill.json` 파싱 가능
- 각 스킬에 자동 진행, 검증 루프, 확장 루프 내용 포함

## 라이선스

MIT License
