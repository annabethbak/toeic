#!/usr/bin/env python3
"""가이드 글마다 이전·다음 가이드 이동(nav.gnav)을 본문 끝 cta 앞에 넣는다.
이미 있으면 건너뛴다. 순서는 아래 ORDER 한 곳에서 관리한다.
실행: python3 scripts/add-guide-nav.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE = ROOT / 'guide'

ORDER = [
    ('strategy', '파트별 문제풀이 전략'),
    ('part2', 'Part 2 질의응답 공략'),
    ('part3-4', 'Part 3·4 공략'),
    ('part5-6', 'Part 5·6 공략'),
    ('part5-speed', 'Part 5 시간 줄이는 법'),
    ('part5-preposition-conjunction', '전치사와 접속사 구분법'),
    ('part5-tense-voice', '시제와 수동태 함정'),
    ('part6-text-completion', 'Part 6 장문 빈칸 공략'),
    ('part7', 'Part 7 공략'),
    ('part7-time-management', 'Part 7 시간 배분과 근거 찾기'),
    ('rc-grammar', 'RC 문법 유형 10가지'),
    ('business-vocab-collocations', '비즈니스 영어 콜로케이션'),
    ('25-day-plan', '25일 학습 계획 사용법'),
    ('score-plan', '점수대별 공부 계획'),
    ('shadowing', 'LC 쉐도잉 연습법'),
    ('vocab', '800점 어휘 학습법'),
    ('day-before', '시험 전날 체크리스트'),
]


def nav(i):
    parts = []
    if i > 0:
        parts.append(f'<a class="prev" href="{ORDER[i-1][0]}.html"><span>← 이전 가이드</span><b>{ORDER[i-1][1]}</b></a>')
    if i < len(ORDER) - 1:
        parts.append(f'<a class="next" href="{ORDER[i+1][0]}.html"><span>다음 가이드 →</span><b>{ORDER[i+1][1]}</b></a>')
    if len(parts) < 2:
        parts.append('<a class="full" href="index.html"><span>가이드 목록</span><b>학습 가이드 전체 보기</b></a>')
    inner = ''.join(parts)
    return f'  <nav class="gnav" aria-label="가이드 이동">{inner}</nav>\n'


def main():
    for i, (slug, _) in enumerate(ORDER):
        p = GUIDE / f'{slug}.html'
        s = p.read_text(encoding='utf8')
        if 'class="gnav"' in s:
            print('skip', slug)
            continue
        marker = '  <div class="cta">'
        if marker not in s:
            print('NO CTA', slug)
            continue
        s = s.replace(marker, nav(i) + marker, 1)
        p.write_text(s, encoding='utf8')
        print('nav', slug)


if __name__ == '__main__':
    main()
