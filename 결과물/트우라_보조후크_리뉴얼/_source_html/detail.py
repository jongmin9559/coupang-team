from base import *

P = {}

def head(sub, main, dark=False, top=110):
    col = '#cfd2d6' if dark else '#333'
    return f"""<div class='c' style='position:absolute;left:0;top:{top}px;width:780px'>
<div class='b' style='font-size:40px;color:{col}'>{sub}</div>
<div class='blk {'w' if dark else ''}' style='font-size:96px;margin-top:14px'>{main}</div></div>"""

def cp(n, sub, main, desc, dark=False, top=110):
    col = '#cfd2d6' if dark else '#444'
    return f"""<div class='c' style='position:absolute;left:0;top:{top}px;width:780px'>
<span class='pill' style='background:{'#D7FF1F' if dark else '#15171A'};color:{'#15171A' if dark else '#D7FF1F'};font-size:24px;padding:12px 28px'>CHECK POINT {n}</span>
<div class='b' style='font-size:38px;color:{col};margin-top:36px'>{sub}</div>
<div class='blk {'w' if dark else ''}' style='font-size:92px;margin-top:12px'>{main}</div>
<div class='m' style='font-size:30px;color:{'#aeb3b9' if dark else '#666'};margin-top:26px;line-height:1.5'>{desc}</div></div>"""

# ===== 01 후킹 헤더 + 메인 히어로
icons = [('악력 분산', '등에 집중'), ('스틸 후크', '고강도'), ('손목 패드', '넓고 탄탄'), ('프리사이즈', '14~22cm')]
P['detail01'] = f"""
<div style='position:absolute;left:0;top:0;width:780px;height:420px;background:#fff'></div>
<div class='c' style='position:absolute;left:0;top:100px;width:780px'>
  <div class='b' style='font-size:44px;color:#222'>악력 먼저 풀려서 등운동 망쳤다면</div>
  <div class='blk it' style='font-size:116px;margin-top:16px'><span class='hl'>등이</span> 먼저 터진다</div>
</div>
<div class='grain' style='position:absolute;left:0;top:420px;width:780px;height:1920px'></div>
<div class='slash' style='left:470px;top:420px;width:120px;height:1100px;opacity:.10'></div>
<div class='c' style='position:absolute;left:0;top:520px;width:780px'>
  <span class='pill' style='border:2px solid #D7FF1F;color:#D7FF1F;font-size:24px;padding:10px 30px;letter-spacing:.2em'>TRWRA</span>
  <div class='b' style='font-size:36px;color:#cfd2d6;margin-top:34px'>풀업 · 데드리프트 · 로우 · 랫풀다운</div>
  <div class='blk v' style='font-size:94px;margin-top:16px'>트우라 턱걸이<br>보조후크</div>
  <div class='xb it w' style='font-size:38px;margin-top:26px'>바는 후크가 걸고, 당기는 건 등으로</div>
</div>
<div style='position:absolute;left:60px;top:1180px;width:660px;height:560px;border-radius:50%;background:radial-gradient(ellipse,rgba(215,255,31,.35),rgba(215,255,31,0) 65%)'></div>
<img src='{A}pair.png' style='position:absolute;left:40px;top:1100px;width:700px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.7))'>
<span class='pill' style='position:absolute;left:560px;top:1120px;background:#D7FF1F;color:#15171A;font-size:30px;padding:14px 28px;transform:rotate(6deg)'>2개 1세트</span>
<div style='position:absolute;left:40px;top:1740px;width:700px;display:grid;grid-template-columns:1fr 1fr;gap:20px'>
 {''.join(f"<div style='background:#23262B;border-radius:20px;padding:40px 0;text-align:center;border:1px solid #33373e'><div class='m' style='font-size:26px;color:#aeb3b9'>{b}</div><div class='blk v' style='font-size:40px;margin-top:8px'>{a}</div></div>" for a,b in icons)}
</div>
<div class='c xb' style='position:absolute;left:0;top:2200px;width:780px;font-size:30px;color:#8A8F98;letter-spacing:.3em'>PULL MORE · GRIP LESS</div>
"""

# ===== 02 공감 + 전환
pains = [('✋', '손바닥이 먼저 아파요', '물집·통증에 세트가 끊겨요'), ('😣', '등보다 악력이 먼저 풀려요', '정작 등은 자극이 덜 와요'), ('📉', '마지막 2개를 못 채워요', '개수가 늘지 않아 답답해요')]
P['detail02'] = f"""
<div style='position:absolute;inset:0;background:#F2F3F5'></div>
{head('운동 좀 해봤다면', '이런 경험<br>있으시죠?')}
<div style='position:absolute;left:50px;top:500px;width:680px'>
 {''.join(f"<div style='background:#fff;border-radius:24px;padding:34px 36px;margin-bottom:24px;display:flex;gap:28px;align-items:center;box-shadow:0 8px 24px rgba(0,0,0,.06)'><div style='font-size:64px'>{e}</div><div><div class='blk' style='font-size:40px'>{t}</div><div class='m' style='font-size:28px;color:#777;margin-top:8px'>{d}</div></div></div>" for e,t,d in pains)}
</div>
<div style='position:absolute;left:0;top:1130px;width:780px;text-align:center'>
  <svg width='60' height='80' viewBox='0 0 60 80'><path d='M30 0v62M8 42l22 26 22-26' stroke='#15171A' stroke-width='8' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>
</div>
<div style='position:absolute;left:0;top:1260px;width:780px;height:1080px;overflow:hidden'>
  <img class='ph' src='{A}man.jpg' style='width:780px;height:1080px;object-position:50% 20%'>
  <div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,23,26,.1) 30%,rgba(21,23,26,.95) 80%)'></div>
  <div class='c' style='position:absolute;left:0;top:760px;width:780px'>
    <div class='b w' style='font-size:40px'>이제 손 말고</div>
    <div class='blk v' style='font-size:100px;margin-top:10px'>등에 집중하세요</div>
  </div>
</div>
"""

# ===== 03 비교표
rows = [('악력 부담', '큼', '보통', '적음'), ('착용 방법', '-', '바에 감기', '걸기만'), ('세트마다', '-', '다시 감기', '바로 걸기'), ('손바닥 보호', '없음', '보통', '패드 지지'), ('손목 지지', '없음', '보통', '넓은 패드')]
def cell(t, me=False, bad=False):
    if me:
        return f"<div class='xb' style='font-size:30px;color:#15171A'>{t}</div>"
    return f"<div class='b' style='font-size:28px;color:#8A8F98'>{t}</div>"
table = ''.join(f"<div style='display:grid;grid-template-columns:170px 1fr 1fr 1fr;align-items:center;height:118px;border-bottom:2px solid #E3E5E8;text-align:center'><div class='xb' style='font-size:28px;text-align:left;padding-left:24px'>{r[0]}</div>{cell(r[1])}{cell(r[2])}{cell(r[3],True)}</div>" for r in rows)
P['detail03'] = f"""
<div style='position:absolute;inset:0;background:#fff'></div>
{head('맨손 · 스트랩 · 후크', '<span class="hl">꼭 비교</span>해 보세요')}
<div style='position:absolute;left:30px;top:420px;width:720px'>
 <div style='display:grid;grid-template-columns:170px 1fr 1fr 1fr;height:300px;align-items:end;text-align:center'>
  <div></div>
  <div><div style='width:140px;height:140px;border-radius:50%;background:#F2F3F5;margin:0 auto;display:flex;align-items:center;justify-content:center;font-size:66px;filter:grayscale(1)'>✋</div><div class='xb' style='font-size:28px;color:#8A8F98;margin:18px 0 20px'>맨손</div></div>
  <div><div style='width:140px;height:140px;border-radius:50%;background:#F2F3F5;margin:0 auto;display:flex;align-items:center;justify-content:center'><svg width='90' height='90' viewBox='0 0 90 90'><rect x='5' y='38' width='80' height='14' rx='7' fill='#9AA0A8'/><path d='M40 15c25 5 25 55 0 60-18 3-14-38 6-40 22-2 26 40 4 48' stroke='#5c6168' stroke-width='8' fill='none' stroke-linecap='round'/></svg></div><div class='xb' style='font-size:28px;color:#8A8F98;margin:18px 0 20px'>리프팅 스트랩</div></div>
  <div style='position:relative'><div style='width:160px;height:160px;border-radius:50%;background:#15171A;margin:0 auto;display:flex;align-items:center;justify-content:center;border:5px solid #D7FF1F'><img src='{A}single.png' style='height:120px'></div><div class='blk' style='font-size:30px;margin:16px 0 20px'>트우라 후크</div></div>
 </div>
 <div style='position:relative'>
  <div style='position:absolute;left:543px;top:-14px;width:180px;height:620px;border:5px solid #D7FF1F;border-radius:22px;background:rgba(215,255,31,.18)'></div>
  <div style='position:relative'>{table}</div>
 </div>
</div>
<div style='position:absolute;left:0;top:1420px;width:780px;height:920px;background:#15171A'></div>
<div class='c' style='position:absolute;left:0;top:1520px;width:780px'>
  <div class='b' style='font-size:38px;color:#cfd2d6'>세트마다 감고 푸는 번거로움 끝</div>
  <div class='blk w' style='font-size:96px;margin-top:14px'><span class='v'>감지 말고,</span><br>걸어라</div>
</div>
<div style='position:absolute;left:60px;top:1850px;width:660px;height:420px;border-radius:28px;overflow:hidden;border:4px solid #D7FF1F'>
  <img class='ph' src='{A}step3.jpg' style='width:660px;height:420px;object-position:50% 45%'>
  <span class='pill' style='position:absolute;left:24px;bottom:24px;background:#D7FF1F;color:#15171A;font-size:32px;padding:12px 28px'>바에 착- 걸면 끝</span>
</div>
"""

# ===== 04 CHECK POINT 01 악력 분산
P['detail04'] = f"""
<div class='dark' style='position:absolute;inset:0'></div>
{cp('01', '손 대신 후크가 바를 걸어요', '악력 걱정 끝', '하중이 손가락이 아닌 손목 패드로 나뉘어<br>당기는 힘을 등과 팔에 온전히 쓸 수 있어요.', True)}
<div style='position:absolute;left:40px;top:760px;width:700px;height:760px;border-radius:30px;overflow:hidden'>
  <img class='ph' src='{A}step3.jpg' style='width:700px;height:760px;object-position:50% 40%'>
  <div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.75))'></div>
  <svg style='position:absolute;left:0;top:0' width='700' height='760' viewBox='0 0 700 760'>
    <g stroke='#D7FF1F' stroke-width='14' fill='none' stroke-linecap='round' stroke-linejoin='round'>
      <path d='M120 260 V560 M85 520 l35 45 35-45'/><path d='M580 260 V560 M545 520 l35 45 35-45'/>
    </g>
  </svg>
  <div class='xb w c' style='position:absolute;left:0;bottom:40px;width:700px;font-size:38px'>무게는 <span class='v'>손목 패드</span>로 쭉-</div>
</div>
<div style='position:absolute;left:40px;top:1580px;width:700px;display:flex;gap:20px'>
  <div style='flex:1;background:#23262B;border-radius:24px;padding:36px 30px'>
    <div class='xb gr' style='font-size:26px'>BEFORE · 맨손</div>
    <div class='blk' style='font-size:40px;color:#9AA0A8;margin-top:14px'>손이 먼저<br>풀려요</div>
    <div style='height:22px;border-radius:11px;background:#3a3e45;margin-top:34px;overflow:hidden'><div style='width:40%;height:100%;background:#9AA0A8'></div></div>
    <div class='m' style='font-size:24px;color:#8A8F98;margin-top:12px'>등 자극</div>
  </div>
  <div style='flex:1;background:#D7FF1F;border-radius:24px;padding:36px 30px'>
    <div class='xb' style='font-size:26px;color:#333'>AFTER · 트우라</div>
    <div class='blk' style='font-size:40px;margin-top:14px'>등이 끝까지<br>버텨요</div>
    <div style='height:22px;border-radius:11px;background:rgba(0,0,0,.15);margin-top:34px;overflow:hidden'><div style='width:92%;height:100%;background:#15171A'></div></div>
    <div class='m' style='font-size:24px;color:#333;margin-top:12px'>등 자극</div>
  </div>
</div>
<div class='c m' style='position:absolute;left:0;top:2060px;width:780px;font-size:22px;color:#6b7078'>* 이해를 돕기 위한 예시 그래프이며, 개인차가 있을 수 있어요.</div>
<div class='c' style='position:absolute;left:0;top:2140px;width:780px'><span class='blk w' style='font-size:52px'>그래서 <span class='v'>1개 더!</span></span></div>
"""

# ===== 05 CHECK POINT 02 스틸 후크
P['detail05'] = f"""
<div style='position:absolute;inset:0;background:#fff'></div>
{cp('02', '바를 꽉 물고 든든하게', '고강도 스틸 후크', '단단한 스틸 후크가 바에 착 걸려<br>고중량 당기기에도 흔들림 없이 잡아줘요.')}
<div style='position:absolute;left:0;top:760px;width:780px;height:1580px;background:linear-gradient(180deg,#F2F3F5,#e6e8eb)'></div>
<div style='position:absolute;left:140px;top:860px;width:500px;height:500px;border-radius:50%;background:radial-gradient(circle,#fff 0%,rgba(255,255,255,0) 70%)'></div>
<img src='{A}single.png' style='position:absolute;left:250px;top:860px;height:760px;filter:drop-shadow(0 40px 50px rgba(0,0,0,.35))'>
<div style='position:absolute;left:30px;top:900px;width:240px'>
  <div class='xb' style='font-size:22px;letter-spacing:.12em;color:#8A8F98'>HOOK</div>
  <div class='blk' style='font-size:36px;margin-top:4px'><span class='hl'>곡선형 후크</span></div>
  <div class='m' style='font-size:24px;color:#555;margin-top:8px'>바에 착 감기는 모양</div>
</div>
<div style='position:absolute;left:30px;top:1250px;width:220px'>
  <div class='xb' style='font-size:22px;letter-spacing:.12em;color:#8A8F98'>STRAP</div>
  <div class='blk' style='font-size:36px;margin-top:4px'><span class='hl'>나일론</span></div>
  <div class='m' style='font-size:24px;color:#555;margin-top:8px'>질기고 탄탄한 원단</div>
</div>
<div style='position:absolute;left:30px;top:1600px;width:240px'>
  <div class='xb' style='font-size:22px;letter-spacing:.12em;color:#8A8F98'>VELCRO</div>
  <div class='blk' style='font-size:36px;margin-top:4px'><span class='hl'>벨크로 고정</span></div>
  <div class='m' style='font-size:24px;color:#555;margin-top:8px'>단단하게 착- 고정</div>
</div>
<div style='position:absolute;left:40px;top:1920px;width:700px;background:#15171A;border-radius:28px;padding:44px 40px;display:flex;justify-content:space-around;text-align:center'>
  {''.join(f"<div><div class='blk v' style='font-size:44px'>{a}</div><div class='m' style='font-size:24px;color:#aeb3b9;margin-top:8px'>{b}</div></div>" for a,b in [('STEEL','고강도 후크'),('NYLON','스트랩 원단'),('x2','양손 1세트')])}
</div>
"""

# ===== 06 CHECK POINT 03 손목
P['detail06'] = f"""
<div class='dark' style='position:absolute;inset:0'></div>
{cp('03', '벨크로로 내 손목에 딱', '손목 14~22cm', '손목 둘레 약 14~22cm까지 자유롭게 조절돼요.<br>넓은 패드가 손목을 감싸 하중을 받쳐줘요.', True)}
<div style='position:absolute;left:40px;top:760px;width:700px;height:720px;border-radius:30px;overflow:hidden'>
  <img class='ph' src='{A}step1.jpg' style='width:700px;height:720px'>
  <span class='pill' style='position:absolute;left:24px;top:24px;background:#D7FF1F;color:#15171A;font-size:30px;padding:12px 26px'>넓은 손목 패드</span>
</div>
<div style='position:absolute;left:40px;top:1530px;width:700px;background:#23262B;border-radius:30px;padding:50px 44px'>
  <div class='xb w' style='font-size:34px'>손목 둘레 조절 범위</div>
  <div style='position:relative;height:120px;margin-top:40px'>
    <div style='position:absolute;left:0;top:40px;width:100%;height:20px;border-radius:10px;background:#3a3e45'></div>
    <div style='position:absolute;left:18%;top:40px;width:64%;height:20px;border-radius:10px;background:#D7FF1F'></div>
    <div class='blk v' style='position:absolute;left:12%;top:76px;font-size:36px'>14cm</div>
    <div class='blk v' style='position:absolute;left:76%;top:76px;font-size:36px'>22cm</div>
  </div>
  <div class='m' style='font-size:26px;color:#aeb3b9;margin-top:30px'>가는 손목도, 굵은 손목도 벨크로로 착- 맞춰요</div>
</div>
<div style='position:absolute;left:40px;top:1990px;width:700px;display:flex;gap:20px'>
  {''.join(f"<div style='flex:1;border:2px solid #D7FF1F;border-radius:24px;padding:34px 0;text-align:center'><div style='font-size:52px'>{e}</div><div class='blk w' style='font-size:34px;margin-top:10px'>{t}</div></div>" for e,t in [('🙋‍♂️','남성'),('🙋‍♀️','여성'),('🔄','프리사이즈')])}
</div>
"""

# ===== 07 CHECK POINT 04 4가지 운동
ex = ''.join(f"""<div style='position:relative;width:340px;height:570px;border-radius:24px;overflow:hidden'>
<img class='ph' src='{A}{f}.jpg' style='width:340px;height:570px;object-position:50% {y}%'>
<div style='position:absolute;left:0;bottom:0;width:100%;height:170px;background:linear-gradient(transparent,rgba(0,0,0,.9))'></div>
<div style='position:absolute;left:24px;bottom:24px'><div class='m w' style='font-size:22px;opacity:.8'>{s}</div><div class='blk v' style='font-size:40px'>{t}</div></div></div>"""
    for f, t, s, y in [('ex_pull', '풀업', '광배·등 전체', 30), ('ex_dead', '데드리프트', '고중량 당기기', 40), ('ex_row', '바벨로우', '등 두께', 40), ('ex_lat', '랫풀다운', '광배 너비', 30)])
P['detail07'] = f"""
<div style='position:absolute;inset:0;background:#F2F3F5'></div>
{cp('04', '당기는 운동이라면 어디든', '하나로 4가지', '풀업부터 데드리프트까지,<br>트우라 하나면 등운동 루틴이 완성돼요.')}
<div style='position:absolute;left:40px;top:760px;width:700px;display:flex;flex-wrap:wrap;gap:20px'>{ex}</div>
<div style='position:absolute;left:40px;top:1980px;width:700px;background:#15171A;border-radius:28px;padding:44px 40px'>
  <div class='blk w' style='font-size:40px'>이럴 땐 <span class='v'>안 써도</span> 돼요</div>
  <div class='m' style='font-size:28px;color:#aeb3b9;margin-top:14px;line-height:1.5'>벤치프레스·스쿼트처럼 미는 운동이나<br>악력 자체를 키우는 날엔 맨손을 추천해요.</div>
</div>
"""

# ===== 08 사용방법
st = ''.join(f"""<div style='display:flex;gap:30px;align-items:center;margin-bottom:56px'>
<div style='position:relative;width:370px;height:370px;border-radius:24px;overflow:hidden;flex:none'><img class='ph' src='{A}step{i}.jpg' style='width:370px;height:370px'></div>
<div><span class='pill' style='background:#15171A;color:#D7FF1F;font-size:24px;padding:10px 22px'>STEP 0{i}</span>
<div class='blk' style='font-size:46px;margin-top:18px'>{t}</div><div class='m' style='font-size:27px;color:#555;margin-top:12px;line-height:1.45'>{d}</div></div></div>"""
    for i, t, d in [(1, '감고', '손목에 패드를 감고<br>벨크로로 착- 고정'), (2, '걸고', '후크 방향을<br>손바닥 쪽으로 맞춰요'), (3, '당기면 끝', '바에 후크를 걸고<br>바로 운동 시작!')])
P['detail08'] = f"""
<div style='position:absolute;inset:0;background:#fff'></div>
{head('처음 써도 헤매지 않아요', '착용은 <span class="hl">3단계</span>')}
<div style='position:absolute;left:40px;top:440px;width:700px'>{st}</div>
<div style='position:absolute;left:40px;top:1820px;width:700px;background:#F2F3F5;border-radius:28px;padding:44px 40px'>
  <div class='blk' style='font-size:36px'>⚠️ 사용 전 확인하세요</div>
  {''.join(f"<div class='m' style='font-size:27px;color:#444;margin-top:18px'>· {t}</div>" for t in ['운동 전 벨크로가 단단히 붙었는지 확인해요','후크는 손바닥 쪽을 향하게 착용해요','당기는 운동 전용이에요 (미는 운동 X)','손상된 부분이 있으면 사용을 멈춰주세요'])}
</div>
"""

# ===== 09 Q&A
qa = [('여자 손목에도 맞나요?', '손목 둘레 약 14~22cm까지 벨크로로 조절돼서 남녀 모두 쓰실 수 있어요.'),
      ('한 세트에 몇 개인가요?', '2개 1세트예요. 양손에 바로 착용하실 수 있어요.'),
      ('어떤 운동에 쓰나요?', '풀업, 데드리프트, 바벨로우, 랫풀다운처럼 당기는 운동에 쓰시면 돼요.'),
      ('벤치프레스에도 되나요?', '미는 운동용은 아니에요. 당기는 운동에만 사용해 주세요.'),
      ('초보도 쓸 수 있나요?', '감고, 걸고, 당기면 끝이라 처음 쓰셔도 어렵지 않아요.')]
P['detail09'] = f"""
<div style='position:absolute;inset:0;background:#F2F3F5'></div>
{head('궁금한 점, 미리 알려드려요', '자주 묻는 <span class="hl">질문</span>')}
<div style='position:absolute;left:40px;top:440px;width:700px'>
 {''.join(f"<div style='background:#fff;border-radius:24px;margin-bottom:28px;overflow:hidden;box-shadow:0 6px 20px rgba(0,0,0,.05)'><div style='background:#15171A;padding:26px 34px;display:flex;gap:16px;align-items:center'><span class='blk v' style='font-size:40px'>Q.</span><span class='xb w' style='font-size:34px'>{q}</span></div><div style='padding:30px 34px;display:flex;gap:16px'><span class='blk' style='font-size:40px;color:#bfc3c9'>A.</span><span class='m' style='font-size:29px;color:#333;line-height:1.5;padding-top:4px'>{a}</span></div></div>" for q,a in qa)}
</div>
<div style='position:absolute;left:0;top:1800px;width:780px;height:540px;background:#15171A;overflow:hidden'>
  <div class='slash' style='left:520px;top:0;width:110px;height:600px;opacity:.12'></div>
  <img src='{A}pair.png' style='position:absolute;left:385px;top:130px;width:365px'>
  <div style='position:absolute;left:50px;top:120px'>
    <div class='b' style='font-size:34px;color:#cfd2d6'>오늘 등운동부터</div>
    <div class='blk v' style='font-size:66px;margin-top:10px'>손 말고<br>등으로!</div>
    <span class='pill' style='display:inline-block;margin-top:30px;background:#D7FF1F;color:#15171A;font-size:28px;padding:12px 26px'>트우라 보조후크</span>
  </div>
</div>
"""

# ===== 10 INFORMATION
info = [('상품명', '트우라 턱걸이 보조후크'), ('브랜드', '트우라 (TRWRA)'), ('구성', '보조후크 2개 (1세트)'), ('재질', '고강도 스틸 후크, 나일론/벨크로'),
        ('크기', '약 13.5 x 7.5cm'), ('스트랩 길이', '약 35cm'), ('손목 둘레', '약 14~22cm (벨크로 조절)'), ('용도', '풀업, 데드리프트, 바벨로우, 랫풀다운')]
P['detail10'] = f"""
<div style='position:absolute;inset:0;background:#fff'></div>
<div style='position:absolute;left:60px;top:110px'>
  <div style='width:60px;height:8px;background:#D7FF1F'></div>
  <div class='m' style='font-size:30px;letter-spacing:.2em;color:#8A8F98;margin-top:24px'>INFORMATION</div>
  <div class='blk' style='font-size:72px;margin-top:6px'>제품 정보</div>
</div>
<div style='position:absolute;left:0;top:420px;width:780px;height:900px;background:#F2F3F5'></div>
<img src='{A}single_l.png' style='position:absolute;left:250px;top:500px;height:640px'>
<div style='position:absolute;left:190px;top:500px;width:3px;height:640px;background:#15171A'></div>
<div style='position:absolute;left:176px;top:500px;width:30px;height:3px;background:#15171A'></div>
<div style='position:absolute;left:176px;top:1137px;width:30px;height:3px;background:#15171A'></div>
<div class='xb' style='position:absolute;left:40px;top:800px;font-size:30px'>약<br>13.5cm</div>
<div style='position:absolute;left:250px;top:1190px;width:430px;height:3px;background:#15171A'></div>
<div class='xb c' style='position:absolute;left:250px;top:1210px;width:430px;font-size:30px'>약 7.5cm</div>
<span class='pill' style='position:absolute;left:560px;top:480px;background:#15171A;color:#D7FF1F;font-size:30px;padding:12px 26px'>x 2개</span>
<div style='position:absolute;left:40px;top:1400px;width:700px;border-top:4px solid #15171A'>
 {''.join(f"<div style='display:flex;border-bottom:2px solid #E3E5E8;padding:26px 10px'><span class='xb' style='font-size:27px;width:190px;color:#15171A'>{k}</span><span class='m' style='font-size:27px;color:#444'>{v}</span></div>" for k,v in info)}
</div>
<div class='m' style='position:absolute;left:40px;top:2160px;font-size:22px;color:#8A8F98'>* 측정 방법에 따라 약간의 오차가 있을 수 있어요.</div>
"""
