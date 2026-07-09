# Claude Code Homepage Autonomous Skill

Claude Code용 Inspect→Plan→Build→Verify→Repair 워크플로 기반 홈페이지 제작 스킬

## 파일 구성

- `SKILL.md`: 도구에 등록할 핵심 스킬 지침
- `START_PROMPT.md`: 바로 붙여 넣어 실행하는 시작 프롬프트
- `DEFAULTS.md`: 정보 부족 시 기본값
- `VALIDATION_HARNESS.md`: 검증 루프와 하네스
- `skill.json`: 스킬 메타데이터
- `examples/input_homepage_brief.md`: 입력 예시
- `checklists/final_verification.md`: 최종 검증 체크리스트

## 사용 방법

1. `SKILL.md` 내용을 해당 도구의 지침 또는 프로젝트 컨텍스트에 등록합니다.
2. `START_PROMPT.md` 내용을 새 작업에 붙여 넣습니다.
3. `[여기에 홈페이지 설계서 붙여넣기]` 부분에 사용자의 홈페이지 설계 정보를 넣습니다.
4. 에이전트가 추가 질문 없이 기본값 보완, 제작, 검증, 수정, 확장 제안까지 진행하게 합니다.

## 핵심 특징

- 추가 질문 없이 자동 진행
- 정보 부족 시 기본값 보완
- 11개 섹션 단일 페이지 구조
- 검증 하네스 포함
- 최대 3회 자동 수정 루프
- 최종 검증 보고서 포함
