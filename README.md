# ai-office

클로드 · GPT · 피클이 함께하는 AI 회의실.

## 회의 진행 방식
1. Claude Code 세션(`ai-office` 환경)에서 회의 주제를 말한다.
2. **클로드**: 세션의 Claude가 직접 참여한다.
3. **GPT**: Claude가 `python3 ask_gpt.py --context <회의록> "질문"` 으로 의견을 받아온다.
4. **피클**: 공개 API가 없어 수동으로 전달한다. Claude가 질문을 정리해 주면 피클 앱에 붙여넣고, 받은 답을 세션에 다시 붙여넣는다.
5. 회의록은 `meetings/YYYY-MM-DD-주제.md` 로 저장하고 커밋한다.

## 설정
- OpenAI API 키: claude.ai 클라우드 환경 `ai-office` → Edit → Network secrets 에 `api.openai.com` 용으로 등록한다(레포에 키를 넣지 않는다).
- 모델 변경: 환경 변수 `OPENAI_MODEL` (기본값 `gpt-5`).
