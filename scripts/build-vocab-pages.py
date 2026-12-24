#!/usr/bin/env python3
"""data-words.js의 456개 단어를 정적 HTML 단어장 10쪽(guide/vocab-set-01~10.html)으로 만든다.

- 단어는 가나다순으로 정렬해 10세트(46개 6세트 + 45개 4세트)로 나눈다. 빠지는 단어가 없어야 한다.
- 각 쪽은 scripts/build-guides.py와 같은 머리말·바닥글(사이트 내비, canonical, OG, JSON-LD,
  애드센스, ads.js, analytics.js, 서비스 워커 등록)을 쓰고, 세트별 안내·포인트·자가 점검 3문항을 담는다.
실행: python3 scripts/build-vocab-pages.py
"""
import hashlib
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE = ROOT / 'guide'
SITE = 'https://english800.kr'
DATE = '2026-12-24'
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8541021859032223" crossorigin="anonymous"></script>'
SIZES = [46] * 6 + [45] * 4  # 456개 = 46*6 + 45*4


def asset_hash(rel):
    return hashlib.sha1((ROOT / rel).read_bytes()).hexdigest()[:8]


def load_words():
    src = (ROOT / 'data-words.js').read_text(encoding='utf8')
    m = re.search(r'const\s+WORD_DATA\s*=\s*(".*")\s*;', src, re.S)
    if not m:
        raise SystemExit('WORD_DATA not found in data-words.js')
    raw = json.loads(m.group(1))
    words = []
    for line in raw.split('\n'):
        if not line.strip():
            continue
        parts = line.split('|')
        if len(parts) != 4:
            raise SystemExit(f'bad word line: {line!r}')
        words.append(dict(w=parts[0], p=parts[1], m=parts[2], e=parts[3]))
    return words


SET_META = [
    dict(
        h1='어휘 세트 1: abundant ~ attain (46개)',
        title='TOEIC® 800점 어휘 세트 1: abundant ~ attain (46단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 456개 중 세트 1. abundant부터 attain까지 A로 시작하는 46개 단어의 품사·뜻·예문과 account for, adhere to, at one\'s earliest convenience 표현, 자가 점검 3문항을 정리했습니다.',
        lede='456개 단어를 가나다순으로 열 묶음에 나눈 첫 세트입니다. abundant부터 attain까지 A로 시작하는 46개 단어가 들어 있습니다.',
        intro='이 세트는 뜻은 알지만 막상 문장에서 만나면 헷갈리는 A 시작 어휘가 중심입니다. 표의 예문을 소리 내어 읽고, 아래 <b>짚어 둘 포인트</b>와 자가 점검 3문항으로 확인해 보세요.',
        tips=[
            '<b>account for의 두 가지 뜻</b>: “Exports account for 40% of sales.”처럼 비율을 말할 때는 ‘~을 차지하다’, 이유를 밝힐 때는 ‘설명하다’로 해석합니다.',
            '<b>adhere to와 adjacent</b>: adhere to는 ‘~을 고수하다, 준수하다’, adjacent는 ‘인접한’으로 예문처럼 adjacent to를 동반합니다. to를 빼먹지 않도록 묶어서 외우세요.',
            '<b>acquire · acquisition · acknowledge</b>: acquire(인수하다; 얻다)의 명사형이 acquisition(인수, 습득)이고, acknowledge(인정하다; 수령을 알리다)는 철자가 비슷해 보여도 뜻이 다릅니다. “Please acknowledge receipt.”는 ‘수령을 알려 주세요’라는 뜻입니다.',
            '<b>at one\'s earliest convenience</b>: ‘가능한 한 빨리’를 격식 있게 쓰는 표현입니다. “Please reply at your earliest convenience.”처럼 이메일 끝맺음에 자주 나옵니다.',
        ],
    ),
    dict(
        h1='어휘 세트 2: attendance ~ compatible (46개)',
        title='TOEIC® 800점 어휘 세트 2: attendance ~ compatible (46단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 2. attendance부터 compatible까지 46개 단어와 be accustomed to, call off, bring about 표현, attribute·attire·attendance 구분, 자가 점검 3문항을 정리했습니다.',
        lede='attendance부터 compatible까지 46개 단어를 담았습니다. be + 과거분사 + to 패턴과 취소·변경에 쓰는 동사구가 많습니다.',
        intro='이 구간에는 전치사 to를 동반하는 표현(be accustomed to, be committed to, be subject to)이 몰려 있습니다. to 뒤에 어떤 형태가 오는지 신경 써서 읽어 보세요.',
        tips=[
            '<b>be accustomed to · be committed to</b>: 여기서 to는 전치사라서 뒤에 동명사(-ing)나 명사가 옵니다. “be accustomed to working late”, “be committed to customer satisfaction”처럼 쓰고 동사원형을 붙이지 않습니다.',
            '<b>attribute A to B</b>: ‘A를 B의 덕분으로 보다’라는 뜻입니다. “He attributes his success to hard work.”처럼 쓰고, 수동태 “The increase is attributed to strong demand.”도 자주 나옵니다.',
            '<b>call off · commence · carry out</b>: call off ‘취소하다’(cancel), commence ‘시작하다’(begin), carry out ‘수행하다’입니다. 이미 아는 단어로 바꿔 기억하면 독해에서 빨리 읽힙니다.',
            '<b>attendance · attire · attribute</b>: 철자가 닮은 세 단어입니다. attendance는 ‘참석, 출석(자 수)’, attire는 ‘복장’, attribute는 ‘속성; ~의 덕분으로 보다’입니다. “business attire”처럼 짝으로 외우세요.',
            '<b>cater · commute · clientele</b>: cater는 ‘음식을 공급하다; 맞추다’(cater to), commute는 ‘통근(하다)’, clientele은 ‘고객층’입니다. 서비스·사무실 지문에 자주 등장합니다.',
        ],
    ),
    dict(
        h1='어휘 세트 3: compensation ~ dedicated (46개)',
        title='TOEIC® 800점 어휘 세트 3: compensation ~ dedicated (46단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 3. compensation부터 dedicated까지 46개 단어. complimentary·complement·comprehensive 구분, comply with, comprise, criteria의 복수 취급과 자가 점검 3문항.',
        lede='compensation부터 dedicated까지 C–D 46개 단어입니다. 철자가 비슷한 형용사와 전치사가 붙는 동사가 많아 짝으로 정리해 두면 좋습니다.',
        intro='comprise는 ‘~로 구성하다’로 뒤에 목적어를 바로 씁니다(“The committee comprises five members.”). be composed of와 바꿔 쓸 수 있다는 점도 함께 기억하세요.',
        tips=[
            '<b>complimentary · complement · comprehensive</b>: complimentary는 ‘무료의; 칭찬하는’, complement는 ‘보완하다; 보완물’, comprehensive는 ‘포괄적인’입니다. 형용사 complementary(보완하는)와 철자가 한 글자 차이라 주의하세요.',
            '<b>comply with</b>: comply는 자동사라서 “comply with safety regulations”처럼 with를 동반합니다. 명사형 compliance는 in compliance with ‘~을 준수하여’로 씁니다.',
            '<b>criteria는 복수형</b>: criteria는 criterion의 복수형입니다. “Applicants must meet all the criteria.”처럼 복수로 취급하고, 한 가지 기준이면 a criterion입니다.',
            '<b>consecutive · concurrent · contrary to</b>: consecutive ‘연속적인’(third consecutive quarter), concurrent ‘동시에 일어나는’, contrary to ‘~와 반대로’입니다. Contrary to expectations처럼 뒤에 명사가 옵니다.',
            '<b>considerable · consistent · constraint</b>: considerable ‘상당한’, consistent ‘일관된’, constraint ‘제약’입니다. consistent with는 ‘~와 일치하는’으로 자주 쓰입니다.',
        ],
    ),
    dict(
        h1='어휘 세트 4: deduct ~ entrepreneur (46개)',
        title='TOEIC® 800점 어휘 세트 4: deduct ~ entrepreneur (46단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 4. deduct부터 entrepreneur까지 46개 단어. economical·economic 구분, deteriorate·diminish·deduct, eligible for, discrepancy, ensure·enroll·enclose와 자가 점검 3문항.',
        lede='deduct부터 entrepreneur까지 D–E 46개 단어를 모았습니다. 철자가 비슷한 어휘가 많은 구간이라 뜻 차이를 짚어 두는 것이 좋습니다.',
        intro='de-와 en-으로 시작하는 단어가 많은 구간입니다. 아래 포인트에서 묶어 비교한 뒤, 표를 다시 훑으며 뜻이 바로 떠오르는지 확인하세요.',
        tips=[
            '<b>economical과 economic</b>: economical은 ‘경제적인, 절약하는’(more economical), economic은 ‘경제의’입니다. 이 세트에는 economical이 실려 있습니다.',
            '<b>deteriorate · diminish · deduct · deficit</b>: deteriorate ‘악화되다’, diminish ‘줄어들다, 감소시키다’, deduct ‘공제하다’, deficit ‘적자·부족’입니다. de-로 시작하는 네 단어를 뜻으로 묶어 비교하세요.',
            '<b>eligible for</b>: ‘자격이 있는’이라는 뜻으로 “Full-time staff are eligible for bonuses.”처럼 for와 함께 씁니다. 명사형은 eligibility입니다.',
            '<b>discrepancy · disclose · discontinue</b>: discrepancy는 ‘불일치’(a discrepancy in the figures), disclose는 ‘공개하다’, discontinue는 ‘중단하다’입니다. dis- 앞에 붙는 단어를 묶어 두세요.',
            '<b>ensure · enroll · enclose</b>: ensure ‘보장하다, 확실히 하다’, enroll ‘등록하다’, enclose ‘동봉하다’입니다. 이메일에서 “Please find the invoice enclosed.”는 ‘송장을 동봉했습니다’라는 뜻입니다.',
        ],
    ),
    dict(
        h1='어휘 세트 5: equipment ~ illustrate (46개)',
        title='TOEIC® 800점 어휘 세트 5: equipment ~ illustrate (46단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 5. equipment부터 illustrate까지 46개 단어. 셀 수 없는 명사 equipment, feasible·flexible·fragile, figure out·follow up on 구동사, forecast·foresee와 자가 점검 3문항.',
        lede='equipment부터 illustrate까지 46개 단어입니다. 구동사와 철자가 닮은 형용사가 많아 예문 통째로 익히는 것이 효율적입니다.',
        intro='이 세트에는 ‘알아내다·대신하다·후속 조치하다’처럼 일상적인 구동사가 여러 개 들어 있습니다. 구동사는 동사만 외우지 말고 뒤의 전치사까지 함께 기억하세요.',
        tips=[
            '<b>equipment는 셀 수 없는 명사</b>: equipments라고 쓰지 않습니다. “Safety equipment must be worn at all times.”처럼 단수 동사를 쓰고, 하나를 셀 때는 a piece of equipment라고 합니다.',
            '<b>feasible · flexible · fragile</b>: feasible ‘실현 가능한’, flexible ‘유연한’, fragile ‘깨지기 쉬운’입니다. 철자가 비슷해 보여도 뜻이 완전히 다르니 보기 네 개가 함께 나오면 먼저 뜻을 구분하세요.',
            '<b>figure out · fill in for · follow up on</b>: figure out ‘알아내다’, fill in for ‘~을 대신하다’, follow up on ‘후속 조치를 하다’입니다. 전치사를 바꾸면 뜻이 달라지므로 통째로 외우세요.',
            '<b>forecast · foresee · gauge</b>: forecast ‘예측(하다)’, foresee ‘예견하다’, gauge ‘측정하다; 계기’입니다. “Sales are forecast to rise.”처럼 forecast to가 자주 쓰입니다.',
            '<b>exceed · expedite</b>: exceed는 ‘초과하다’, expedite는 ‘신속히 처리하다’입니다. exped- 안에 ‘빠르게’라는 뜻이 들어 있다고 기억하면 헷갈리지 않습니다.',
        ],
    ),
    dict(
        h1='어휘 세트 6: immediately ~ look into (46개)',
        title='TOEIC® 800점 어휘 세트 6: immediately ~ look into (46단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 6. immediately부터 look into까지 46개 단어. 매우 귀중한 invaluable, installation과 installment, liable·liability, in accordance with 계열 전치사구와 자가 점검 3문항.',
        lede='immediately부터 look into까지 46개 단어입니다. 뜻을 잘못 알기 쉬운 invaluable과 설치·할부를 가르는 명사가 이 세트의 포인트입니다.',
        intro='in-으로 시작하는 전치사구가 네 개나 들어 있습니다. 뒤에는 모두 명사가 온다는 공통점이 있으니 묶어서 읽어 보세요.',
        tips=[
            '<b>invaluable은 ‘가치가 없는’이 아니다</b>: invaluable은 ‘매우 귀중한’이라는 뜻입니다. in-이 부정어처럼 보여도 “Your advice was invaluable.”은 ‘조언이 매우 귀중했다’는 칭찬입니다.',
            '<b>installation과 installment</b>: installation은 ‘설치’, installment는 ‘할부(금); 1회분’입니다. “Installation is free with purchase.”와 “pay in monthly installments”를 짝으로 외우세요.',
            '<b>liable · liability</b>: “The company is not liable for lost items.”의 liable은 ‘책임이 있는’입니다. 명사 liability는 ‘책임, 부채’로 “accepted liability for the damage”처럼 씁니다.',
            '<b>in-으로 시작하는 전치사구</b>: in accordance with ‘~에 따라’, in compliance with ‘~을 준수하여’, in light of ‘~을 고려하여’, in the event of ‘~의 경우에’입니다. 뒤에는 모두 명사가 옵니다.',
            '<b>impose · implement · leverage</b>: impose ‘부과하다’(A fee is imposed on late payments.), implement ‘시행하다’, leverage ‘활용하다; 영향력’입니다.',
        ],
    ),
    dict(
        h1='어휘 세트 7: loyalty ~ personnel (45개)',
        title='TOEIC® 800점 어휘 세트 7: loyalty ~ personnel (45단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 7. loyalty부터 personnel까지 45개 단어. overlook·oversee·oversight 구분, on account of·on behalf of, lucrative·meticulous·moderate, perishable merchandise와 자가 점검 3문항.',
        lede='loyalty부터 personnel까지 45개 단어를 담았습니다. oversee 계열처럼 철자가 비슷한 단어와 on으로 시작하는 전치사구가 눈에 띕니다.',
        intro='out-으로 시작하는 단어(outlet, outline, outsource, outstanding, overdue)가 다섯 개 들어 있습니다. 같은 접두사라도 뜻이 달라서 문맥을 봐야 합니다.',
        tips=[
            '<b>overlook · oversee · oversight</b>: overlook은 ‘간과하다; 내려다보다’, oversee는 ‘감독하다’, oversight는 ‘실수, 간과; 감독’입니다. “The hotel overlooks the harbor.”는 ‘호텔에서 항구가 내려다보인다’는 뜻입니다.',
            '<b>on account of · on behalf of</b>: on account of는 because of와 같은 ‘~때문에’, on behalf of는 ‘~을 대표하여, 대신하여’입니다. “I\'m writing on behalf of Mr. Lee.”처럼 씁니다.',
            '<b>lucrative · meticulous · moderate</b>: lucrative ‘수익성 좋은’, meticulous ‘꼼꼼한’, moderate는 ‘적당한’ 또는 동사로 ‘(토론의) 사회를 보다’입니다. “a lucrative contract”처럼 짝으로 외우세요.',
            '<b>perishable과 merchandise</b>: perishable은 ‘부패하기 쉬운’으로 “Perishable goods must be refrigerated.”처럼 상품과 함께 씁니다. merchandise는 ‘상품’이라는 뜻의 셀 수 없는 명사입니다.',
            '<b>out-으로 시작하는 어휘</b>: outlet ‘매장, 콘센트, 배출구’, outline ‘개요(를 서술하다)’, outsource ‘외주를 주다’, outstanding ‘뛰어난; 미지불된’, overdue ‘기한이 지난’입니다. outstanding과 overdue는 청구서 문맥에서 특히 자주 나옵니다.',
        ],
    ),
    dict(
        h1='어휘 세트 8: persuade ~ reference (45개)',
        title='TOEIC® 800점 어휘 세트 8: persuade ~ reference (45단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 8. persuade부터 reference까지 45개 단어. postpone과 put off, predecessor와 proceeds, prior·prerequisite·preliminary, prominent·prevalent·premium, rebate·recipient와 자가 점검 3문항.',
        lede='persuade부터 reference까지 45개 단어입니다. 같은 뜻을 다르게 쓰는 표현과 철자가 비슷한 p·r 어휘가 몰려 있습니다.',
        intro='이 세트에는 ‘미루다’를 뜻하는 postpone과 put off가 함께 들어 있습니다. 이렇게 같은 뜻의 두 표현을 한 세트에서 묶어 보면 독해에서 바꿔 쓰기를 알아보기 쉬워집니다.',
        tips=[
            '<b>put off = postpone</b>: 둘 다 ‘미루다’입니다. pick up은 ‘(물건을) 찾아오다, 태우러 가다’로 “I\'ll pick up the samples at noon.”처럼 씁니다.',
            '<b>predecessor와 proceeds</b>: predecessor는 ‘전임자’, proceeds는 ‘수익금’입니다. “All proceeds will go to charity.”처럼 복수형으로 쓰입니다.',
            '<b>prior · prerequisite · preliminary</b>: prior ‘이전의’(prior experience), prerequisite ‘전제 조건’, preliminary ‘예비의’입니다. 모두 ‘먼저’라는 뜻이 바탕에 있습니다.',
            '<b>prominent · prevalent · premium</b>: prominent ‘저명한; 눈에 띄는’, prevalent ‘널리 퍼진’, premium ‘할증금, 보험료; 고급의’입니다. “Online shopping is prevalent among young people.”를 기억하세요.',
            '<b>recipient · rebate · quota</b>: recipient ‘수령인’, rebate ‘환불, 리베이트’, quota ‘할당량’입니다. “claim a $50 rebate”는 ‘50달러 환급을 청구하다’, “exceeded her sales quota”는 ‘판매 할당량을 초과했다’입니다.',
        ],
    ),
    dict(
        h1='어휘 세트 9: refund ~ subscription (45개)',
        title='TOEIC® 800점 어휘 세트 9: refund ~ subscription (45단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 9. refund부터 subscription까지 45개 단어. refund와 reimburse 차이, retain·remainder·reminder, respectively·regardless of, stipulate·streamline·scrutiny와 자가 점검 3문항.',
        lede='refund부터 subscription까지 45개 단어입니다. 돈·규정과 관련된 어휘와 구동사가 많습니다.',
        intro='re-로 시작하는 단어가 길게 이어지는 구간입니다. refund와 reimburse처럼 한국어로 비슷하게 옮겨지는 단어는 누가 누구에게 돈을 돌려주는지까지 구분해 두세요.',
        tips=[
            '<b>refund와 reimburse</b>: refund는 ‘환불(하다)’으로 고객이 낸 돈을 돌려주는 것, reimburse는 ‘상환하다, 변제하다’로 이미 쓴 비용을 보전해 주는 것입니다. “Travel expenses will be reimbursed.”를 기억하세요.',
            '<b>retain · remainder · reminder</b>: retain ‘보유하다, 유지하다’(retain your receipt), remainder ‘나머지’, reminder ‘알림; 상기시키는 것’입니다. “This is a reminder about tomorrow\'s meeting.”처럼 씁니다.',
            '<b>respectively와 regardless of</b>: respectively는 ‘각각’, regardless of는 ‘~에 상관없이’입니다. “Sales rose 5% and 8%, respectively.”처럼 순서대로 대응할 때 respectively를 붙입니다.',
            '<b>stipulate · streamline · scrutiny</b>: stipulate ‘규정하다, 명시하다’, streamline ‘간소화하다’, scrutiny ‘정밀 조사’입니다. “under close scrutiny”는 ‘정밀 조사를 받는 상태’입니다.',
            '<b>run out of · sign up for · set up</b>: run out of ‘~이 다 떨어지다’, sign up for ‘~에 등록하다’, set up ‘설치하다, 준비하다’입니다. 전치사까지 함께 암기하세요.',
        ],
    ),
    dict(
        h1='어휘 세트 10: subsidiary ~ yield (45개)',
        title='TOEIC® 800점 어휘 세트 10: subsidiary ~ yield (45단어 단어장) | English800',
        desc='TOEIC® 800점 목표 어휘 세트 10. subsidiary부터 yield까지 45개 단어. waive와 wave, vacancy·vacate, viable·versatile·sustainable, turnover·transaction·transit, take over·turn in과 자가 점검 3문항.',
        lede='subsidiary부터 yield까지 45개 단어로 456개 정적 단어장의 마지막 세트입니다. 철자가 비슷한 형용사와 구동사가 많습니다.',
        intro='마지막 세트는 s부터 y까지입니다. 표를 다 읽은 뒤에는 10개 세트 자가 점검을 모두 다시 풀어 보고, 틀린 단어만 학습하기의 단어 카드로 넘겨 복습하세요.',
        tips=[
            '<b>waive와 wave</b>: 발음이 같은 두 단어입니다. waive는 ‘(권리·요금을) 면제하다, 포기하다’이고 wave는 ‘흔들다’입니다. “The bank waived the annual fee.”는 ‘은행이 연회비를 면제했다’는 뜻입니다.',
            '<b>vacancy · vacate</b>: vacancy는 ‘공석; 빈방’, vacate는 ‘비우다’입니다. “There is a vacancy in the accounting department.”는 구직 문맥, “Guests must vacate rooms by noon.”은 체크아웃 안내입니다.',
            '<b>viable · versatile · sustainable</b>: viable ‘실행 가능한’, versatile ‘다용도의, 다재다능한’, sustainable ‘지속 가능한’입니다. “not economically viable”는 ‘경제성이 없다’는 뜻입니다.',
            '<b>turnover · transaction · transit</b>: turnover ‘이직률; 매출액’, transaction ‘거래’, transit ‘운송, 수송’입니다. “The package was damaged in transit.”는 ‘운송 중 파손’이라는 뜻입니다.',
            '<b>take over · turn in · withdraw</b>: take over ‘인계받다’, turn in ‘제출하다’, withdraw ‘철회하다; 인출하다’입니다. “Please turn in your reports by noon.”처럼 제출 기한과 함께 자주 나옵니다.',
        ],
    ),
]


def esc(s):
    return html.escape(s, quote=False)


def cloze(word, example):
    """예문에서 단어를 한 번 빈칸으로 바꾼다. 정확히 찾지 못하면 None."""
    pat = re.compile(r'(?<![A-Za-z])' + re.escape(word) + r'(?![A-Za-z])', re.I)
    m = pat.search(example)
    if not m:
        return None
    return example[:m.start()] + '__BLANK__' + example[m.end():]


def quiz_html(chunk):
    """세트에서 3문항을 골라 빈칸 문제와 정답 details를 만든다."""
    picks = [1, len(chunk) // 2, len(chunk) - 2]
    out = []
    for n, idx in enumerate(picks, 1):
        it = chunk[idx]
        c = cloze(it['w'], it['e'])
        if c is not None:
            sentence = esc(c).replace('__BLANK__', '<span class="blank">&nbsp;</span>')
            q = (f'<p><span class="sp">Q{n}</span><span class="en">{sentence}</span> '
                 f'<span class="ko">(뜻: {esc(it["m"])})</span></p>')
        else:
            q = (f'<p><span class="sp">Q{n}</span><span class="ko">‘{esc(it["m"])}’에 해당하는 '
                 f'이 세트의 {esc(it["p"])} 단어를 쓰세요.</span></p>')
        a = (f'<details><summary>정답 보기</summary><p><span class="ok">정답: {esc(it["w"])}</span> '
             f'<span class="ko">({esc(it["p"])} {esc(it["m"])} — {esc(it["e"])})</span></p></details>')
        out.append(f'  <div class="ex">\n    {q}\n    {a}\n  </div>')
    return '\n'.join(out)


def head(slug, meta):
    url = f'{SITE}/guide/{slug}.html'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "English800", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "학습 가이드", "item": SITE + "/guide/"},
            {"@type": "ListItem", "position": 3, "name": meta['h1'], "item": url}]},
        {"@type": "Article", "headline": meta['h1'], "description": meta['desc'], "url": url,
         "inLanguage": "ko-KR", "image": SITE + "/assets/og.png", "datePublished": DATE,
         "dateModified": DATE, "author": {"@type": "Organization", "name": "쑤우라이프"},
         "publisher": {"@type": "Organization", "name": "쑤우라이프"}, "isAccessibleForFree": True}]}
    css_v = asset_hash('assets/site.css')
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(meta["title"])}</title>
<meta name="description" content="{html.escape(meta["desc"], quote=True)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="English800 — 25일 무료 영어 듣기·독해 학습">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{html.escape(meta["title"], quote=True)}">
<meta property="og:description" content="{html.escape(meta["desc"], quote=True)}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap">
<link rel="stylesheet" href="../assets/site.css?v={css_v}">
{ADS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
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
'''


def tail():
    return f'''
</article>
<div class="ad-slot bottom ad-gap-bottom" data-slot="bottom" aria-label="광고"><b>AD</b><span>하단 광고</span></div>
</main>
<footer class="site-foot"><div class="in"><nav aria-label="사이트 정보"><a href="../privacy.html">개인정보처리방침</a><a href="../contact.html">문의</a><a href="../guide/index.html">학습 가이드</a></nav><p class="tm" lang="en">TOEIC® is a registered trademark of ETS. This product is not endorsed or approved by ETS.</p><p>English800은 ETS 및 YBM과 관련이 없는 비공식 독립 학습 사이트이며, ETS의 승인이나 후원을 받지 않았습니다. 모든 문항은 자체 제작한 연습 문제이며, ETS 공식 교재·기출문제·음원·로고를 사용하지 않습니다.</p><p>© 2026 쑤우라이프</p></div></footer>
<script src="../assets/analytics.js?v={asset_hash('assets/analytics.js')}" defer></script>
<script src="../assets/ads.js?v={asset_hash('assets/ads.js')}" defer></script>
<script>if('serviceWorker' in navigator&&/(^|\\\\.)english800\\\\.kr$|^localhost$|^127\\\\.0\\\\.0\\\\.1$/.test(location.hostname)){{addEventListener('load',()=>navigator.serviceWorker.register('/sw.js').catch(()=>{{}}));}}</script>
</body>
</html>
'''


def gnav(i, total, sets):
    """이전·다음 세트 이동(gnav). 첫·마지막 세트에는 가이드 목록 링크를 함께 둔다."""
    parts = []
    if i > 0:
        prev = sets[i - 1]
        parts.append(f'<a class="prev" href="vocab-set-{i:02d}.html"><span>← 이전 세트</span><b>어휘 세트 {i} · {esc(prev["range"])}</b></a>')
    if i < total - 1:
        nxt = sets[i + 1]
        parts.append(f'<a class="next" href="vocab-set-{i + 2:02d}.html"><span>다음 세트 →</span><b>어휘 세트 {i + 2} · {esc(nxt["range"])}</b></a>')
    if len(parts) < 2:
        parts.append('<a class="full" href="index.html#vocab-sets"><span>가이드 목록</span><b>학습 가이드 전체 보기</b></a>')
    return '  <nav class="gnav" aria-label="가이드 이동">' + ''.join(parts) + '</nav>'


def page(i, chunk, sets):
    meta = SET_META[i]
    slug = f'vocab-set-{i + 1:02d}'
    words_range = f'{chunk[0]["w"]} ~ {chunk[-1]["w"]}'
    rows = []
    for it in chunk:
        rows.append(
            f'      <tr><td><b class="word" lang="en">{esc(it["w"])}</b></td><td>{esc(it["p"])}</td>'
            f'<td>{esc(it["m"])}</td><td lang="en">{esc(it["e"])}</td></tr>')
    tips = '\n'.join(f'    <li>{t}</li>' for t in meta['tips'])
    body = f'''  <div class="crumb"><a href="index.html">학습 가이드</a> › 어휘 세트 {i + 1}</div>
  <div class="eyebrow">어휘 · 정적 단어장 {i + 1} / 10</div>
  <h1>{esc(meta["h1"])}</h1>
  <p class="lede">{esc(meta["lede"])}</p>
  <p class="notice">이 페이지의 단어와 예문은 English800 단어 학습을 위해 직접 만든 것이며, ETS 공식 교재나 실제 시험 문항이 아닙니다. TOEIC®은 ETS의 등록 상표입니다.</p>
  <p>{meta["intro"]}</p>
  <p>단어를 외우는 순서와 간격 반복 규칙은 <a href="vocab.html">800점 어휘 학습법</a>, Part 5 어휘 문제에서 뜻을 가려내는 법은 <a href="business-vocab-collocations.html">비즈니스 영어 콜레이션</a>에서 이어서 볼 수 있습니다.</p>

  <h2>어휘 세트 {i + 1} 단어 목록 ({len(chunk)}개)</h2>
  <p class="sub">가나다순 • {esc(words_range)}</p>
  <div class="tbl"><table>
    <thead><tr><th>단어</th><th>품사</th><th>뜻</th><th>예문</th></tr></thead>
    <tbody>
{chr(10).join(rows)}
    </tbody>
  </table></div>

  <h2>이 세트에서 짚어 둘 포인트</h2>
  <ul>
{tips}
  </ul>

  <h2>3문항 자가 점검</h2>
  <p>빈칸에 들어갈 단어를 위 목록에서 찾아보세요. 정답은 펼쳐서 확인합니다.</p>
{quiz_html(chunk)}

{gnav(i, len(SET_META), sets)}
  <div class="cta"><p>세트 {i + 1}을 다 봤다면 단어 카드로 반복 복습하세요. 하루 새 단어 15개 기준으로 456개 전체를 이어서 풀 수 있습니다.</p><span class="cta-btns"><a class="btn ghost" href="vocab.html">어휘 학습법</a><a class="btn" href="../index.html">단어 카드로 복습하기</a></span></div>
'''
    return head(slug, meta) + body + tail()


def main():
    words = load_words()
    words.sort(key=lambda x: x['w'].lower())
    if len(words) != 456:
        print(f'warning: {len(words)} words (expected 456)')
    sets = []
    idx = 0
    for sz in SIZES:
        chunk = words[idx:idx + sz]
        sets.append(dict(chunk=chunk, range=f'{chunk[0]["w"]} ~ {chunk[-1]["w"]}'))
        idx += sz
    assert idx == len(words) and len(sets) == len(SET_META) == 10
    total_words = 0
    for i, st in enumerate(sets):
        slug = f'vocab-set-{i + 1:02d}'
        out = page(i, st['chunk'], sets)
        (GUIDE / f'{slug}.html').write_text(out, encoding='utf8')
        total_words += len(st['chunk'])
        print(f'wrote guide/{slug}.html ({len(st["chunk"])} words, {len(out)} bytes)')
    print(f'total words written: {total_words} (data-words.js: {len(words)})')


if __name__ == '__main__':
    main()
