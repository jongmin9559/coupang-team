from base import *

S = 1000
P = {}

# ---- 썸네일: 흰 배경 누끼
P['thumbnail'] = f"""
<div style='position:absolute;inset:0;background:#fff'></div>
<div style='position:absolute;left:170px;top:800px;width:660px;height:60px;border-radius:50%;background:radial-gradient(ellipse,rgba(0,0,0,.22),rgba(0,0,0,0) 70%)'></div>
<img src='{A}pair.png' style='position:absolute;left:70px;top:150px;width:860px'>
"""

# ---- 추가 1: 가장 강한 후킹 (등이 먼저 터진다)
P['add01'] = f"""
<div class='dark' style='position:absolute;inset:0'></div>
<img class='ph' src='{A}step3.jpg' style='position:absolute;left:0;top:330px;width:1000px;height:670px;object-position:50% 40%'>
<div style='position:absolute;left:0;top:330px;width:1000px;height:670px;background:linear-gradient(180deg,#15171A 0%,rgba(21,23,26,0) 30%,rgba(21,23,26,0) 62%,#15171A 100%)'></div>
<div style='position:absolute;left:0;top:60px;width:1000px' class='c'>
  <div class='b w' style='font-size:44px'>악력이 먼저 풀려서 고민이었다면</div>
  <div class='blk v it' style='font-size:136px;margin-top:16px'>등이 먼저 터진다</div>
</div>
<div style='position:absolute;left:0;top:820px;width:1000px;display:flex;justify-content:center;gap:18px'>
  <span class='pill' style='background:#D7FF1F;color:#15171A;font-size:34px;padding:16px 34px'>바는 후크가 걸고</span>
  <span class='pill' style='background:#fff;color:#15171A;font-size:34px;padding:16px 34px'>당기는 건 등으로</span>
</div>
"""

# ---- 추가 2: 감지 말고 걸어라 (스트랩 vs 후크)
P['add02'] = f"""
<div style='position:absolute;inset:0;background:#F2F3F5'></div>
<div class='c' style='position:absolute;left:0;top:56px;width:1000px'>
  <div class='b' style='font-size:42px;color:#333'>세트마다 감고 푸는 번거로움 끝</div>
  <div class='blk' style='font-size:128px;margin-top:10px'><span class='hl'>감지 말고</span>, 걸어라</div>
</div>
<div style='position:absolute;left:50px;top:340px;width:430px;height:600px;border-radius:28px;background:#fff;border:3px solid #D5D8DD;overflow:hidden'>
  <div class='xb c' style='background:#9AA0A8;color:#fff;font-size:34px;padding:18px 0'>일반 리프팅 스트랩</div>
  <svg width='430' height='300' viewBox='0 0 430 300' style='display:block;margin-top:10px'>
    <rect x='20' y='120' width='390' height='44' rx='22' fill='#9AA0A8'/>
    <path d='M150 60 C 260 80, 260 210, 150 230 C 60 240, 80 120, 170 110 C 280 100, 300 220, 200 250' stroke='#5c6168' stroke-width='22' fill='none' stroke-linecap='round'/>
    <text x='300' y='70' font-size='40' font-weight='900' fill='#5c6168' font-family='Pretendard'>칭칭~</text>
  </svg>
  <div style='padding:0 34px'>
    <div class='b' style='font-size:30px;display:flex;align-items:center;gap:12px;margin-top:8px'>{xmark(36)} 바에 여러 번 감기</div>
    <div class='b' style='font-size:30px;display:flex;align-items:center;gap:12px;margin-top:16px'>{xmark(36)} 세트마다 다시 감기</div>
  </div>
</div>
<div style='position:absolute;left:520px;top:320px;width:440px;height:640px;border-radius:28px;background:#15171A;border:5px solid #D7FF1F;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.25)'>
  <div class='xb c' style='background:#D7FF1F;color:#15171A;font-size:36px;padding:20px 0'>트우라 보조후크</div>
  <img class='ph' src='{A}step3.jpg' style='width:440px;height:330px;object-position:50% 45%'>
  <div style='padding:0 30px'>
    <div class='b w' style='font-size:31px;display:flex;align-items:center;gap:12px;margin-top:22px'>{check(38)} 바에 착 걸면 끝</div>
    <div class='b w' style='font-size:31px;display:flex;align-items:center;gap:12px;margin-top:16px'>{check(38)} 손 떼면 바로 분리</div>
  </div>
</div>
<div class='blk' style='position:absolute;left:452px;top:590px;width:96px;height:96px;border-radius:50%;background:#15171A;color:#D7FF1F;font-size:40px;display:flex;align-items:center;justify-content:center;border:4px solid #fff'>VS</div>
"""

# ---- 추가 3: 고강도 스틸 후크 구조
P['add03'] = f"""
<div class='grain' style='position:absolute;inset:0'></div>
<div class='slash' style='left:610px;top:-40px;width:150px;height:1100px;opacity:.10'></div>
<div class='c' style='position:absolute;left:0;top:56px;width:1000px'>
  <div class='b' style='font-size:42px;color:#cfd2d6'>바를 꽉 물고 든든하게 버텨요</div>
  <div class='blk w' style='font-size:124px;margin-top:10px'><span class='v'>고강도</span> 스틸 후크</div>
</div>
<img src='{A}single.png' style='position:absolute;left:345px;top:300px;height:640px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))'>
<div style='position:absolute;left:40px;top:360px;width:300px'>
  <div class='xb v' style='font-size:22px;letter-spacing:.1em'>POINT 1</div>
  <div class='xb w' style='font-size:36px;margin-top:6px'>고강도 스틸</div>
  <div class='m' style='font-size:26px;color:#aeb3b9;margin-top:6px'>휘청임 없이 단단한 후크</div>
</div>
<div style='position:absolute;left:250px;top:440px;width:165px;height:3px;background:#D7FF1F'></div>
<div style='position:absolute;left:40px;top:690px;width:300px'>
  <div class='xb v' style='font-size:22px;letter-spacing:.1em'>POINT 2</div>
  <div class='xb w' style='font-size:36px;margin-top:6px'>나일론 스트랩</div>
  <div class='m' style='font-size:26px;color:#aeb3b9;margin-top:6px'>하중을 손목으로 분산</div>
</div>
<div style='position:absolute;left:300px;top:770px;width:120px;height:3px;background:#D7FF1F'></div>
<div style='position:absolute;left:800px;top:560px;width:190px'>
  <div class='xb v' style='font-size:22px;letter-spacing:.1em'>POINT 3</div>
  <div class='xb w' style='font-size:36px;margin-top:6px'>벨크로 고정</div>
  <div class='m' style='font-size:26px;color:#aeb3b9;margin-top:6px'>운동 중에도 흔들림 없이</div>
</div>
<div style='position:absolute;left:720px;top:640px;width:70px;height:3px;background:#D7FF1F'></div>
"""

# ---- 추가 4: 4가지 운동
tiles = ''.join(f"""<div style='position:relative;width:445px;height:330px;border-radius:22px;overflow:hidden'>
<img class='ph' src='{A}{f}.jpg' style='width:445px;height:330px;object-position:50% {y}%'>
<div style='position:absolute;left:0;bottom:0;width:100%;height:110px;background:linear-gradient(transparent,rgba(0,0,0,.85))'></div>
<span class='pill' style='position:absolute;left:20px;bottom:20px;background:#D7FF1F;color:#15171A;font-size:30px;padding:10px 24px'>{t}</span></div>"""
    for f, t, y in [('ex_pull', '풀업', 30), ('ex_dead', '데드리프트', 40), ('ex_row', '바벨로우', 40), ('ex_lat', '랫풀다운', 30)])
P['add04'] = f"""
<div class='dark' style='position:absolute;inset:0'></div>
<div class='c' style='position:absolute;left:0;top:52px;width:1000px'>
  <div class='b' style='font-size:42px;color:#cfd2d6'>당기는 운동이라면 어디든 OK</div>
  <div class='blk w' style='font-size:124px;margin-top:10px'>하나로 <span class='v'>4가지</span></div>
</div>
<div style='position:absolute;left:45px;top:290px;width:910px;display:flex;flex-wrap:wrap;gap:20px'>{tiles}</div>
"""

# ---- 추가 5: 프리사이즈
P['add05'] = f"""
<div style='position:absolute;inset:0;background:#fff'></div>
<div class='c' style='position:absolute;left:0;top:56px;width:1000px'>
  <div class='b' style='font-size:42px;color:#333'>벨크로로 내 손목에 딱 맞게 착</div>
  <div class='blk' style='font-size:120px;margin-top:10px'>손목 <span class='hl'>14~22cm</span></div>
</div>
<div style='position:absolute;left:90px;top:330px;width:500px;height:500px;border-radius:50%;border:26px solid #F2F3F5'></div>
<svg style='position:absolute;left:90px;top:330px' width='500' height='500' viewBox='0 0 500 500'>
  <circle cx='250' cy='250' r='237' fill='none' stroke='#D7FF1F' stroke-width='26' stroke-dasharray='1100 1500' stroke-linecap='round' transform='rotate(-90 250 250)'/>
</svg>
<img src='{A}single_l.png' style='position:absolute;left:200px;top:400px;height:360px'>
<div style='position:absolute;left:640px;top:380px;width:320px'>
  <div class='xb gr' style='font-size:26px'>MIN</div>
  <div class='blk' style='font-size:84px'>14<span style='font-size:44px'>cm</span></div>
  <div style='width:60px;height:4px;background:#15171A;margin:24px 0'></div>
  <div class='xb gr' style='font-size:26px'>MAX</div>
  <div class='blk' style='font-size:84px'>22<span style='font-size:44px'>cm</span></div>
</div>
<div class='c' style='position:absolute;left:0;top:880px;width:1000px'>
  <span class='pill' style='background:#15171A;color:#D7FF1F;font-size:34px;padding:16px 40px'>남녀 누구나 프리사이즈</span>
</div>
"""

# ---- 추가 6: 맨손 vs 후크 (손바닥)
P['add06'] = f"""
<div class='dark' style='position:absolute;inset:0'></div>
<div class='c' style='position:absolute;left:0;top:56px;width:1000px'>
  <div class='b' style='font-size:42px;color:#cfd2d6'>물집·굳은살 걱정 줄이고 운동만</div>
  <div class='blk w' style='font-size:124px;margin-top:10px'>손바닥 <span class='v'>지킴이</span></div>
</div>
<div style='position:absolute;left:50px;top:320px;width:430px;height:620px;border-radius:26px;background:#23262B;padding:36px'>
  <div class='xb' style='font-size:38px;color:#9AA0A8'>맨손 운동</div>
  <div style='margin-top:30px'>
   {''.join(f"<div class='b' style='font-size:31px;color:#cfd2d6;display:flex;gap:14px;align-items:center;margin-top:28px'>{xmark(38,'#3a3e45','#9AA0A8')}{t}</div>" for t in ['손바닥 물집·통증','악력이 먼저 소진','마지막 1~2개 실패','바가 손에서 미끄덩'])}
  </div>
</div>
<div style='position:absolute;left:520px;top:300px;width:430px;height:660px;border-radius:26px;background:#D7FF1F;padding:40px 36px'>
  <div class='blk' style='font-size:40px'>트우라 후크</div>
  <div style='margin-top:30px'>
   {''.join(f"<div class='xb' style='font-size:31px;display:flex;gap:14px;align-items:center;margin-top:28px'>{check(38,'#15171A','#D7FF1F')}{t}</div>" for t in ['손바닥 부담 줄임','악력 대신 후크가','끝까지 반복 UP','바에 착 고정'])}
  </div>
  <img src='{A}single.png' style='position:absolute;right:20px;bottom:20px;height:210px;opacity:.95'>
</div>
"""

# ---- 추가 7: 착용 3단계
steps = ''.join(f"""<div style='width:296px'>
<div style='position:relative;width:296px;height:300px;border-radius:20px;overflow:hidden'><img class='ph' src='{A}step{i}.jpg' style='width:296px;height:300px'>
<span class='blk' style='position:absolute;left:14px;top:12px;font-size:56px;color:#D7FF1F;text-shadow:0 2px 10px rgba(0,0,0,.6)'>0{i}</span></div>
<div class='xb c' style='font-size:34px;margin-top:22px'>{t}</div><div class='m c' style='font-size:24px;color:#666;margin-top:8px'>{d}</div></div>"""
    for i, t, d in [(1, '감고', '손목에 감아 벨크로 착'), (2, '걸고', '후크를 손바닥 쪽으로'), (3, '당기면 끝', '바에 걸고 운동 시작')])
P['add07'] = f"""
<div style='position:absolute;inset:0;background:#F2F3F5'></div>
<div class='c' style='position:absolute;left:0;top:60px;width:1000px'>
  <div class='b' style='font-size:42px;color:#333'>처음 써도 헤매지 않아요</div>
  <div class='blk' style='font-size:124px;margin-top:10px'>착용은 <span class='hl'>3단계</span></div>
</div>
<div style='position:absolute;left:36px;top:360px;width:928px;display:flex;justify-content:space-between'>{steps}</div>
"""

# ---- 추가 8: 솔직 장단점
P['add08'] = f"""
<div style='position:absolute;inset:0;background:#fff'></div>
<div class='c' style='position:absolute;left:0;top:56px;width:1000px'>
  <div class='b' style='font-size:42px;color:#333'>사기 전에 꼭 확인하세요</div>
  <div class='blk' style='font-size:118px;margin-top:10px'>솔직하게 <span class='hl'>말할게요</span></div>
</div>
<div style='position:absolute;left:50px;top:320px;width:900px;border-radius:26px;background:#15171A;padding:34px 44px'>
  <div class='blk v' style='font-size:40px'>이런 분께 강력 추천</div>
  {''.join(f"<div class='b w' style='font-size:32px;display:flex;gap:16px;align-items:center;margin-top:22px'>{check(38)}{t}</div>" for t in ['등운동 하는데 손이 먼저 풀리는 분','풀업 개수가 늘지 않아 답답한 분','데드리프트 고중량에서 바가 미끄러지는 분'])}
</div>
<div style='position:absolute;left:50px;top:700px;width:900px;border-radius:26px;background:#F2F3F5;padding:34px 44px'>
  <div class='blk' style='font-size:40px;color:#555'>이런 분껜 안 맞아요</div>
  {''.join(f"<div class='b' style='font-size:31px;color:#555;display:flex;gap:16px;align-items:center;margin-top:22px'>{xmark(38)}{t}</div>" for t in ['벤치프레스처럼 미는 운동용','악력 자체를 키우는 게 목표인 분'])}
</div>
"""

# ---- 추가 9: 구성·정보
P['add09'] = f"""
<div style='position:absolute;inset:0;background:#fff'></div>
<div class='c' style='position:absolute;left:0;top:56px;width:1000px'>
  <div class='b' style='font-size:42px;color:#333'>양손에 하나씩, 받자마자 바로</div>
  <div class='blk' style='font-size:124px;margin-top:10px'><span class='hl'>2개 1세트</span></div>
</div>
<div style='position:absolute;left:0;top:300px;width:1000px;height:440px;background:#F2F3F5'></div>
<img src='{A}pair.png' style='position:absolute;left:250px;top:320px;width:500px'>
<div style='position:absolute;left:180px;top:330px;width:3px;height:370px;background:#15171A'></div>
<div class='xb' style='position:absolute;left:60px;top:500px;font-size:28px'>약 13.5cm</div>
<div style='position:absolute;left:300px;top:720px;width:170px;height:3px;background:#15171A'></div>
<div class='xb' style='position:absolute;left:320px;top:676px;font-size:26px;background:#F2F3F5;padding:0 6px'>약 7.5cm</div>
<span class='pill' style='position:absolute;left:770px;top:340px;background:#15171A;color:#D7FF1F;font-size:30px;padding:12px 26px'>x 2개</span>
<div style='position:absolute;left:60px;top:780px;width:880px;display:grid;grid-template-columns:1fr 1fr;gap:14px 30px'>
  {''.join(f"<div style='display:flex;border-bottom:2px solid #E3E5E8;padding:10px 0'><span class='xb gr' style='font-size:26px;width:120px'>{k}</span><span class='b' style='font-size:27px'>{v}</span></div>" for k,v in [('재질','스틸 후크 · 나일론'),('손목둘레','약 14~22cm'),('스트랩','약 35cm'),('구성','보조후크 2개')])}
</div>
"""
