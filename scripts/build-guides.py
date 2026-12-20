#!/usr/bin/env python3
"""새 가이드 글을 기존 guide/*.html 템플릿과 같은 머리말·바닥글로 조립한다.

본문 조각(guide/_frag/*.html)과 아래 ARTICLES 정보를 읽어 guide/<slug>.html 을 만든다.
디자인·메타(canonical, og, 애드센스, 구조화 데이터, 이전·다음 이동)를 한 곳에서 관리하려고 두었다.
실행: python3 scripts/build-guides.py
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE = ROOT / 'guide'
FRAG = GUIDE / '_frag'
SITE = 'https://english800.kr'
DATE = '2026-12-16'
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8541021859032223" crossorigin="anonymous"></script>'

ARTICLES = [
    dict(slug='part5-preposition-conjunction',
         eyebrow='RC · Part 5',
         h1='전치사와 접속사 구분법: 빈칸 뒤 한 단어로 갈린다',
         title='전치사 vs 접속사 구분법: 빈칸 뒤를 보는 Part 5 공략 (TOEIC® 시험 대비) | English800',
         desc='TOEIC® Part 5에서 전치사와 접속사를 헷갈리지 않는 기준. 빈칸 뒤가 절인지 명사구인지로 가르는 법과 although/despite, because/because of, during/while 짝, 자주 나오는 함정을 예문으로 정리했습니다.',
         crumb='전치사와 접속사 구분법'),
    dict(slug='part5-tense-voice',
         eyebrow='RC · Part 5',
         h1='시제와 수동태 함정 정리: 시간 단서와 목적어로 판정하기',
         title='시제·수동태 함정 정리: 시간 단서와 목적어로 고르는 법 (TOEIC® 시험 대비) | English800',
         desc='TOEIC® Part 5 시제·태 문제에서 시간 표현, since/ago, by the time, 수 일치, 목적어 유무로 정답을 좁히는 순서를 예문과 함께 정리했습니다. 수동태로 쓸 수 없는 동사 목록도 담았습니다.',
         crumb='시제와 수동태 함정'),
    dict(slug='part6-text-completion',
         eyebrow='RC · Part 6',
         h1='Part 6 장문 빈칸 공략: 지문 종류부터 문장 삽입까지',
         title='Part 6 장문 빈칸 공략: 문법 빈칸과 문장 삽입 순서 (TOEIC® 시험 대비) | English800',
         desc='TOEIC® Part 6은 지문 4개에 16문항, 지문마다 문장 삽입 문제가 하나씩 들어갑니다. 빈칸을 먼저 표시하고 문법부터 끝낸 뒤 문장 삽입을 푸는 순서와 지시어·접속부사 단서를 예문으로 정리했습니다.',
         crumb='Part 6 장문 빈칸 공략'),
    dict(slug='part7-time-management',
         eyebrow='RC · Part 7',
         h1='Part 7 시간 배분과 근거 찾기: 세트마다 상한을 정하세요',
         title='Part 7 시간 배분과 근거 찾기: 지문 유형별 풀이 순서 (TOEIC® 시험 대비) | English800',
         desc='TOEIC® Part 7 54문항을 55분 안에 끝내는 세트별 시간 상한, 문제 유형별로 지문에서 근거를 찾는 순서, 이중·삼중 지문 연계 문제의 단서를 예문과 함께 정리했습니다.',
         crumb='Part 7 시간 배분과 근거 찾기'),
    dict(slug='business-vocab-collocations',
         eyebrow='어휘 · 비즈니스 영어',
         h1='비즈니스 영어 콜로케이션: 동사와 명사를 묶음으로 외우기',
         title='비즈니스 영어·토익 빈출 콜로케이션 정리 (동사+명사·이메일 표현) | English800',
         desc='submit a report, meet a deadline처럼 함께 쓰이는 동사와 명사를 묶어 정리했습니다. TOEIC® Part 5·6·7과 이메일 지문에 반복해서 나오는 콜로케이션, 혼동 어휘 10쌍, 연습 문제를 담았습니다.',
         crumb='비즈니스 영어 콜로케이션'),
]


def head(a):
    url = f'{SITE}/guide/{a["slug"]}.html'
    bc = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "English800", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "학습 가이드", "item": SITE + "/guide/"},
            {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]},
        {"@type": "Article", "headline": a["title"], "description": a["desc"], "url": url,
         "inLanguage": "ko-KR", "image": SITE + "/assets/og.png", "datePublished": DATE,
         "dateModified": DATE, "author": {"@type": "Organization", "name": "쑤우라이프"},
         "publisher": {"@type": "Organization", "name": "쑤우라이프"}, "isAccessibleForFree": True}]}
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{a["title"]}</title>
<meta name="description" content="{a["desc"]}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="English800 — 25일 무료 영어 듣기·독해 학습">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{a["title"]}">
<meta property="og:description" content="{a["desc"]}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap">
<link rel="stylesheet" href="../assets/site.css?v=02c9688e">
{ADS}
<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#1b2240">
<meta name="naver-site-verification" content="29dcbc2ea68c166db695b1c604a91ce3d51500ad" />
</head>
<body class="page">
<nav class="site-nav" aria-label="사이트 메뉴"><div class="in"><a class="logo" href="../index.html" aria-label="English800 — 25일 무료 영어 듣기·독해 학습">English800<small>25일 무료 영어 듣기·독해 학습</small></a><ul><li><a class="l go" href="../index.html">학습하기</a></li><li><a class="l go" href="../mock.html">모의고사</a></li><li><a class="l" href="../guide/index.html" aria-current="page">학습 가이드</a></li><li><a class="l" href="../about.html">소개</a></li><li><a class="l" href="../contact.html">문의</a></li></ul></div></nav>
<main>
<article>
  <div class="crumb"><a href="index.html">학습 가이드</a> › {a["crumb"]}</div>
  <div class="eyebrow">{a["eyebrow"]}</div>
  <h1>{a["h1"]}</h1>
'''


def tail(a):
    return '''
</article>
<div class="ad-slot bottom ad-gap-bottom" data-slot="bottom" aria-label="광고"><b>AD</b><span>하단 광고</span></div>
</main>
<footer class="site-foot"><div class="in"><nav aria-label="사이트 정보"><a href="../privacy.html">개인정보처리방침</a><a href="../contact.html">문의</a><a href="../guide/index.html">학습 가이드</a></nav><p class="tm" lang="en">TOEIC® is a registered trademark of ETS. This product is not endorsed or approved by ETS.</p><p>English800은 ETS 및 YBM과 관련이 없는 비공식 독립 학습 사이트이며, ETS의 승인이나 후원을 받지 않았습니다. 모든 문항은 자체 제작한 연습 문제이며, ETS 공식 교재·기출문제·음원·로고를 사용하지 않습니다.</p><p>© 2026 쑤우라이프</p></div></footer>
<script src="../assets/analytics.js" defer></script>
<script src="../assets/ads.js?v=c54966ad" defer></script>
<script>if('serviceWorker' in navigator&&/(^|\\.)english800\\.kr$|^localhost$|^127\\.0\\.0\\.1$/.test(location.hostname)){addEventListener('load',()=>navigator.serviceWorker.register('/sw.js').catch(()=>{}));}</script>
</body>
</html>
'''


def main():
    for a in ARTICLES:
        body = (FRAG / f'{a["slug"]}.html').read_text(encoding='utf8').strip()
        out = head(a) + body + tail(a)
        (GUIDE / f'{a["slug"]}.html').write_text(out, encoding='utf8')
        print('wrote', a['slug'], len(out))


if __name__ == '__main__':
    main()
