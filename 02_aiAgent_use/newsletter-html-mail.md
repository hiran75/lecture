# newsletter-html-mail — 뉴스레터 HTML 메일

- 스킬 이름: `newsletter-html-mail` (2026-12-29 작성)
- 실행 명령: 보고 메일을 뉴스레터 형식으로 · 매일 정기 보고 메일

## 이름
뉴스레터 HTML 메일

## 언제 쓰나
보고 메일을 뉴스레터처럼(모바일 1열 카드형 HTML) 보내 달라고 할 때, 그리고 매일 정기 보고 메일(업무지시 DB 현황·업무메일 정리·AI 소식 등)을 보낼 때.

## 단계
내용 정리 → HTML 생성 → 보내기·확인

- **내용**: 보고를 머리(배지·제목·날짜) / 요약 상자 / 절 / 항목 카드로 나눠 적는다.
- **spec**: JSON 한 개로 적는다: `badge` · `title` · `date` · `summary[]` · `sections[{heading, count, empty, items[{title, url, meta, body}]}]` · `footer` · `subject`
- **HTML**: `python3 tools/newsletter_mail.py spec.json out.html args.json` → 뉴스레터 HTML과 `gsk email send` 인자 파일이 나온다.
- **보내기**: `gsk email send --args-file args.json --yes`. 보낸 뒤 보낸메일에서 제목·링크를 확인하고, 광고성(Promotions) 탭으로 가면 `CATEGORY_PROMOTIONS` 레이블을 뗀다.

## 규칙
- 모바일 **1열 카드만** (2열 이상 표 금지).
- 고정 폭(`width:NNNpx`) 금지, `width:100%` + `max-width:640px`.
- CSS 미디어쿼리 대신 **인라인 스타일만**.
- 글자 **13px 이상**(본문 14~16px), `white-space:nowrap` 금지, 줄바꿈은 자연스럽게.
- 링크는 원문 URL을 그대로 쓴다.
- 내용이 없는 절은 `"없음 — …"` 한 줄.
- 건수는 검산(합계)을 적는다.
- 서식은 `tools/db_status_mail.py`와 같다.

## 결과 모양
뉴스레터형 HTML 메일 한 통.

- **머리**: 배지 · 제목 · 날짜줄
- **요약 상자**: 절별 건수
- **절(①~⑥ 등)과 항목 카드**: 제목·링크, 메타, 한 줄 요약
- **바닥**: 기준 시각 · 출처

## 세부 내용 — spec 예

```json
{
  "badge": "WORK MAIL · 업무메일 정리",
  "title": "업무메일 정리",
  "date": "2026-12-29 (화) · 확인 기간 2026-12-28 15:53 ~ 2026-12-29 08:13 KST · 분류 6건",
  "subject": "[업무메일 정리] 2026-12-29 결정·회신·확인",
  "summary": ["① 0건 · ② 0건 · ③ 0건", "④ 0건 · ⑤ 6건 · ⑥ 0건"],
  "sections": [
    {
      "heading": "① 지금 결정해야 할 것",
      "count": 0,
      "empty": "없음 — 이번에 결정이 필요한 메일은 없습니다.",
      "items": []
    },
    {
      "heading": "⑤ 이동·레이블 정리",
      "count": 1,
      "items": [
        {
          "title": "메일 제목",
          "url": "https://…",
          "meta": "보낸 사람 · 12/29 08:02 KST · 기한 12/30",
          "body": "한 줄 요약"
        }
      ]
    }
  ],
  "footer": "기준 2026-12-29 08:13 KST · 출처: 노션 「메일 확인 점검 업무 지침」"
}
```

- `count`는 숫자 그대로 적는다(0이면 `(0)`으로 나온다). 빼면 개수 표시 없음.
- 항목: `title`(필수) · `url`(있으면 링크) · `meta`(보낸 사람·시각·기한) · `body`(한 줄 요약).
- `subject`를 빼면 인자 파일 제목이 `title`이 된다. 정기 보고 제목 규격은 그 보고의 지침을 따른다(예: `[업무메일 정리] YYYY-MM-DD 결정·회신·확인`).
- `to` · `from_account`를 빼면 `hiran@sjcu.ac.kr`로 보낸다.

## 세부 내용 — 서식
- 바깥 배경 `#f4f6f9`, 본문 카드 흰색 `#ffffff`, 테두리 `#dfe5ee` · `#e1e6ee`, 라운드 `8~10px`
- 머리 배지 `11px` · `letter-spacing 1.2px` · `#7a8aa3` · `700` / 큰 제목 `22px` · `800` · `#12233d` / 날짜줄 `13px` · `#6b7a90`
- 요약 상자 배경 `#eef3f9`, 라운드 `6px`, `14px` · 줄높이 `1.75` · `#22364f`
- 절 머리글 `15px` · `800` · `#1f3a5f`, 아래 `2px` 실선 `#1f3a5f`, 건수는 `600` · `#5a6a85`
