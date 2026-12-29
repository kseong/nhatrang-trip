import html, urllib.parse
def t(ko,en): return f'<span class="ko" lang="ko">{ko}</span><span class="en" lang="en">{en}</span>'
MYMAP="https://www.google.com/maps/d/viewer?mid=1glVv6ryuVfGdSsS_CoNP-A92lfddjAQ"  # 갈 곳·식당 전체 지도 (구글 내 지도)
def gmap(q): return "https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote_plus(q)
def gimg(q): return "https://www.google.com/search?tbm=isch&q="+urllib.parse.quote_plus(q)
MAPBTN=t("지도·사진 보기 (구글맵)","Map and photos (Google Maps)")
def pill(k):
    lab={"ok":("확정","Confirmed"),"plan":("예정","Planned"),"idea":("제안","Idea"),"open":("미정","To decide"),"free":("자유","Free day")}[k]
    return f'<span class="pill {k}">{t(*lab)}</span>'
def li(k,ko,en): return f'<li>{pill(k)}<span>{t(ko,en)}</span></li>'
def day(d,wk,we,items):
    items=sorted(items,key=lambda x:'class="pill idea"' in x)
    return f'<div class="day"><div class="d">{d}<small>{t(wk,we)}</small></div><ul>{"".join(items)}</ul></div>'
def go(*shops):
    # 꼭 먹을 것: 음식 아래 '먹을 수 있는 곳' 버튼. shops = (카드 id, 한국어 이름, 영어 이름)
    return '<span class="go"><span class="golab">'+t("먹을 수 있는 곳","Where to eat it")+'</span>'+''.join(f'<a href="#{i}">{t(k,e)}</a>' for i,k,e in shops)+'</span>'
def ul(items): return '<ul class="list">'+''.join(f'<li>{t(k,e)}</li>' for k,e in items)+'</ul>'
# 장소 카드 꼬리표: "종류 · 지역". 지역은 AREA 네 가지 중 하나. 종류 이모지는 EMO.
AREA={"숙소 근처·깜란":"near","시내":"city","시내 북쪽":"north","섬·바다":"sea"}
EMO={"성당":"⛪","구경":"🏛️","야시장":"🏮","해변":"🏖️","머드온천":"♨️","놀이공원":"🎡","섬 투어":"🚤","섬":"🏝️","스파":"💆","네일":"💅","헤드스파":"🧖","이발소":"💈",
     "베트남 음식":"🥢","해산물":"🦞","넴느엉":"🌯","어묵 국수":"🍜","쌀국수":"🍜","반미":"🥖","간식":"🍟","빙수":"🍧","카페·동물":"🐹","카페":"☕","과일":"🥭","시장":"🧺","마트":"🛒","빵집":"🥐","기념품":"🎁"}
def place(cat,tagk,tage,name_k,name_e,dk,de,q=None,extra=None,link=None,linklab=None,menu=None,vn=None,price=None,photo=None,img=None,credit=None,badge=None):
    ex=f'<p class="muted">{t(*extra)}</p>' if extra else ''
    if menu: ex=f'<p class="menu"><b>{t("대표 메뉴","What to order")}</b><br>{t(*menu)}</p>'+ex
    href=link or gmap(q); lab=linklab or MAPBTN
    import re as _re
    pid='p-'+_re.sub(r'[^a-z0-9]+','-',name_e.lower()).strip('-')
    imgh=(f'<figure class="ph"><img src="{img}" alt="{name_e}" loading="lazy">'+(f'<figcaption>{credit}</figcaption>' if credit else '')+'</figure>') if img else ''
    btns=(f'<a class="btn" href="{gmap(q)}" target="_blank" rel="noopener">{t("지도·사진 (구글맵)","Map and photos (Google Maps)")}</a>') if (q and not link) else f'<a class="btn" href="{href}" target="_blank" rel="noopener">{lab}</a>'
    ph=f'<a class="btn alt" href="{photo}" target="_blank" rel="noopener">{t("사진 보기","See a photo")}</a>' if photo else ''
    vnh=f'<p class="vnname" lang="vi">{vn}</p>' if vn else ''
    _sp=SPICE.get(pid)
    _pills=(f'<span class="sp {_sp}">{t(*SPICE_TAG[_sp])}</span>' if _sp else '')+(f'<span>{t(*badge)}</span>' if badge else '')
    bdg=f'<p class="bib">{_pills}</p>' if _pills else ''
    if price: ex=ex+f'<p class="price"><b>{t("가격대","Price")}</b> {t(*price)}</p>'
    typ,area=tagk.split(' · ')
    return f'''<article class="card place" id="{pid}" data-c="{cat}" data-a="{AREA[area]}"><span class="tag"><span aria-hidden="true">{EMO[typ]}</span> {t(tagk,tage)}</span><h3>{t(name_k,name_e)}</h3>{bdg}{vnh}{imgh}<p>{t(dk,de)}</p>{ex}{ph}{btns}</article>'''

# 미슐랭 가이드 베트남(2026)은 하노이·호치민·다낭만. 나트랑은 아직 미슐랭 도시가 아니다 → 아래 #michelin 주석
# 향신료 태그 (카드 이름 아래). mild 향신료 적어요 (맵기와는 다름) / ask 고수 빼면 OK / herb 허브 듬뿍
SPICE_TAG={"mild":("👌 향신료 적어요","👌 Light on herbs"),"ask":("✋ 고수 빼면 OK","✋ OK without cilantro"),"herb":("🌿 허브 듬뿍","🌿 Lots of herbs")}
SPICE={"p-em-oi-cam-ranh":"mild","p-chuon-chuon-kim":"mild","p-madam-phuong":"mild","p-mong-uoc":"mild","p-xom-bien":"mild","p-moc-seafood":"mild","p-vinh-xanh-seafood":"mild",
       "p-pho-hanh-phuc-clay-pot-pho":"ask","p-banh-mi-phan":"ask","p-banh-mi-viet":"ask","p-bun-ca-nguyen-loan":"ask","p-hai-ca":"ask",
       "p-nem-nuong-dang-van-quyen":"herb"}
BIB=("🍽️ 현지인도 줄서는 집. 마음만은 빕구르망*","🍽️ Locals queue here too. Bib Gourmand at heart*")
places=[
 place("see","성당 · 시내","Church · City","나트랑 대성당","Nha Trang Cathedral",
  "1934년에 지은 화강암 고딕 성당. 언덕 위에 있어 계단을 조금 오릅니다. 미사 중에는 내부 관람이 제한됩니다.",
  "A granite Gothic church built in 1934. It sits on a small hill, so there are some steps. Visitors can't tour inside during Mass.",
  "Nha Trang Cathedral",
  ("미사: 월~토 04:45, 17:00 (토요일 17:00은 주일 특전미사) / 주일 05:00, 07:00, 09:30, 16:30, 18:30. 주일 09:50 영어 미사가 있고 나머지는 베트남어입니다. 한국어 미사는 없습니다. <b>2026년 성탄 미사</b>: 12/24 17:00 전야 미사, 18:45 성탄 전야 행사, 20:00 밤 미사(주교님 집전) / 12/25 06:00, 17:00 (나트랑 교구 홈페이지 기준). 민소매와 짧은 옷은 피하고, 자리를 잡으려면 일찍 가세요.",
   "Mass: Mon to Sat 04:45, 17:00 (Saturday 17:00 is the Sunday vigil) / Sundays 05:00, 07:00, 09:30, 16:30, 18:30. There is an English Mass at 09:50 on Sundays; the rest are in Vietnamese. <b>Christmas 2026</b>: Dec 24 vigil Mass 17:00, Christmas vigil program 18:45, night Mass 20:00 (with the bishop) / Dec 25 at 06:00 and 17:00 (from the Nha Trang diocese website). Avoid sleeveless tops and short clothes, and arrive early to find seats."),vn="Nhà thờ Núi (Nhà thờ Chánh Tòa Kitô Vua)"),
 place("see","성당 · 숙소 근처·깜란","Church · Near the resort, Cam Ranh","꾸힌 성당","Cu Hin Church",
  "리조트와 같은 깜하이동 마을(투이찌에우 해안 쪽)에 있는 성당. 2016년에 짓기 시작한 고딕풍 성당으로, 리조트에서 차로 약 12분(10km)으로, 리조트에서 가장 가까운 성당입니다. 시내 대성당은 약 30분 걸립니다. 미사는 베트남어입니다.",
  "A parish church in Cam Hai Dong, the same commune as the resort, on the Thuy Trieu coast. A Gothic-style church begun in 2016, about 12 minutes (10 km) by car, the closest church to the resort. The city cathedral is about 30 minutes away. Mass is in Vietnamese.","Giáo xứ Cù Hin Cam Hải Đông Cam Lâm",vn="Nhà thờ Giáo xứ Cù Hin",
  extra=("평소 미사: 주일(일) 06:00, 토 05:00·19:00, 월·화·목 17:30, 수 05:00, 금 19:30. 2026년 성탄 미사 시간은 교구 시간표에 올라와 있지 않아 확인하지 못했습니다.","Usual Mass times: Sunday 06:00, Saturday 05:00 and 19:00, Monday, Tuesday and Thursday 17:30, Wednesday 05:00, Friday 19:30. Its Christmas 2026 Mass times are not listed on the diocese schedule, so they are not confirmed.")),
 place("see","구경 · 시내 북쪽","Sights · North of city","포나가르 사원","Po Nagar Cham Towers",
  "참파 왕국의 붉은 벽돌 탑. 머드온천에서 차로 5~10분이라 묶어서 가기 좋습니다. 계단이 36개쯤 있고, 아래쪽만 봐도 됩니다.",
  "Red-brick towers from the Champa kingdom. Only 5 to 10 minutes by car from the mud baths, so the two pair well. There are about 36 steps, and the lower level alone is worth seeing.","Po Nagar Cham Towers Nha Trang",vn="Tháp Bà Ponagar"),
 place("see","구경 · 시내","Sights · City","롱선사","Long Son Pagoda",
  "언덕 위 흰 좌불상으로 유명한 절. 불상까지는 계단이 많고, 아래 법당만 봐도 충분합니다.",
  "A temple known for its white seated Buddha on the hill. There are many steps up to the statue, and the main hall below is enough on its own.","Long Son Pagoda Nha Trang",vn="Chùa Long Sơn"),
 place("see","구경 · 시내 북쪽","Sights · North of city","혼총곶","Hon Chong Promontory",
  "바위가 겹겹이 쌓인 해안 전망 포인트. 포나가르 사원과 가깝습니다.",
  "A rocky headland with sea views. Close to Po Nagar.","Hon Chong Promontory Nha Trang",vn="Hòn Chồng"),
 place("see shop","야시장 · 시내","Night market · City","나트랑 야시장","Nha Trang Night Market",
  "해변 근처의 저녁 시장, 17:00~23:00. 기념품, 건과일, 길거리 간식. 간식 위주로 1인 10만~20만 동이면 충분합니다. 해산물 식사는 관광객 가격이라 권하지 않습니다.",
  "An evening market near the beach, 17:00 to 23:00. Souvenirs, dried fruit and street snacks. 100,000 to 200,000 dong per person covers snacks. Full seafood meals here are tourist-priced, so skip those.","Nha Trang Night Market",vn="Chợ đêm Nha Trang"),
 place("see","해변 · 숙소 근처·깜란","Beach · Near the resort, Cam Ranh","바이다이 해변","Bai Dai Beach",
  "숙소에서 차로 7분쯤. 길고 한적한 모래사장. 12월에는 파도가 셀 수 있어 물놀이보다 산책용입니다.",
  "About 7 minutes by car from the resort. A long, quiet stretch of sand. Waves can be strong in December, so think of it as a walk more than a swim.","Bai Dai Beach Cam Ranh",vn="Bãi Dài"),
 place("spa","머드온천 · 시내 북쪽","Mud bath · North of city","아이리조트 머드온천","I-Resort mud bath",
  "머드탕, 온천, 워터파크가 함께 있어 온 가족이 같이 즐기기 좋습니다. 단체 머드탕 1인 35만 동 안팎. 어두운 색 수영복을 챙기세요. 머드탕이 뜨거우니 짧게 하고 물을 자주 드시면 좋습니다.",
  "Mud tubs, hot springs and a water park in one place, so the whole family can enjoy it together. A shared mud tub is about 350,000 dong per person. Bring a dark swimsuit. The mud is hot, so short soaks and plenty of water are a good idea.","I-Resort Nha Trang",vn="I-Resort Nha Trang"),
 place("spa","머드온천 · 시내 북쪽","Mud bath · North of city","탑바 머드온천","Thap Ba mud bath",
  "원조 머드온천. 머드가 진하고 포나가르 사원과 가깝습니다.",
  "The original mud bath. Thicker mud, and close to Po Nagar.","Thap Ba Hot Spring Nha Trang",vn="Suối khoáng nóng Tháp Bà"),
 place("see","놀이공원 · 섬·바다","Theme park · Islands and sea","빈원더스 나트랑","VinWonders Nha Trang",
  "놀이공원, 워터파크, 아쿠아리움, 사파리가 한곳에. 원하는 사람만 따로 가는 일정입니다. 16시 이후 입장권(성인 70만 동 안팎)과 저녁 공연을 묶으면 알뜰합니다.",
  "Rides, a water park, an aquarium and a safari in one place. Optional, for those who want it. The after-16:00 ticket (about 700,000 dong per adult) plus the evening show is the best value.","VinWonders Nha Trang",vn="VinWonders Nha Trang"),
 place("see","섬 투어 · 섬·바다","Boat tour · Islands and sea","호핑투어","Island-hopping tour",
  "배를 타고 섬을 돌며 스노클링. 12월에는 파도 때문에 취소되거나 물이 탁할 수 있어서, 날짜를 미리 못 박지 말고 예보를 본 뒤 예약하세요. 멀미약 준비.",
  "A boat trip around the islands with snorkeling. In December, trips can be cancelled for waves and the water can be cloudy, so book after checking the forecast instead of fixing a date early. Bring motion-sickness pills.",
  link="https://mianhatrang.com/activities/",linklab=t("리조트 액티비티 보기","See resort activities")),
 place("spa","머드온천 · 숙소 근처·깜란","Mud bath · Near the resort, Cam Ranh","100에그 머드온천","100 Egg mud bath",
  "달걀 모양 머드탕으로 유명한 곳. 숙소에서 15~25분 거리입니다.",
  "Known for its egg-shaped mud tubs. Only 15 to 25 minutes from the resort.","Tram Trung 100 Egg Mud Bath Nha Trang",vn="Tắm bùn Trăm Trứng"),
 place("see","섬 · 섬·바다","Island · Islands and sea","혼땀섬 데이패스","Hon Tam Island day pass",
  "보트를 타고 들어가 해변과 수영장에서 하루를 보냅니다. 데이패스 43만 동, 머드 포함 54만 동 안팎. 날씨가 좋은 날만.",
  "A boat ride to an island with a beach and pools for the day. The day pass is about 430,000 dong, or 540,000 with mud bath. Only on a fine day.","Hon Tam Resort Nha Trang",vn="Hòn Tằm"),
 place("spa","스파 · 시내 북쪽","Spa · North of city","센스파","Sen Spa",
  "정원이 있는 스파. 개인 샤워실과 사우나가 있고 평점이 높습니다. 포나가르 사원 일정과 묶기 좋습니다.",
  "A garden spa with private showers and a sauna, and very high ratings. Pairs well with the Po Nagar visit.","Sen Spa Nha Trang",
  price=("시내 스파는 아로마 90분 51만~65만 동, 팁 5만~7만 동이 보통","City spas usually charge 510,000 to 650,000 dong for a 90-minute aroma massage, plus a 50,000 to 70,000 dong tip"),vn="Sen Spa"),
 place("spa","스파 · 시내","Spa · City","아만 스파","Aman Heritage Spa",
  "오일과 핫스톤 마사지로 한국 여행객에게 인기가 많은 스파. 구글맵 리뷰가 1만 개가 넘고 평점도 높습니다. 시내 해산물 식당들과 같은 또히엔타잉 길에 있어 저녁 먹기 전후로 들르기 좋습니다. 10:00부터 엽니다. 예약하고 가는 것이 좋습니다.",
  "A spa popular with Korean travellers for oil and hot-stone massages, with over 10,000 Google reviews and a high rating. On To Hien Thanh street, the same street as several city seafood restaurants, so it fits before or after dinner. Opens at 10:00. Booking ahead is a good idea.","Aman Heritage Spa 83 Tô Hiến Thành Nha Trang",
  menu=("오일 마사지, 핫스톤 마사지","Oil massage, hot stone massage"),vn="Aman Heritage Spa, 83 Tô Hiến Thành",price=('시내 스파 핫스톤 60분 20만~45만 동, 90분 25만~60만 동 안팎 (가이드 기준), 팁 별도', 'City spas: about 200,000 to 450,000 dong for 60 minutes of hot stone, 250,000 to 600,000 dong for 90 minutes (from a guide), tip extra')),
 place("spa","스파 · 시내","Spa · City","웰 스파","Well Spa",
  "깔끔한 시설로 평이 좋은 스파. 핫스톤 마사지와 얼굴 관리(수분 관리)가 많이 언급됩니다. 아만 스파와 같은 길이라 둘 중 예약되는 곳으로 가도 됩니다. 10:00부터 엽니다.",
  "A spa praised for its clean facilities. Reviews often mention the hot stone massage and hydrating facials. On the same street as Aman Heritage Spa, so either works depending on availability. Opens at 10:00.","Well Spa 63 Tô Hiến Thành Nha Trang",
  menu=("핫스톤 마사지, 얼굴 관리","Hot stone massage, facial"),vn="Well Spa, 63 Tô Hiến Thành",price=('시내 스파 핫스톤 60분 20만~45만 동, 90분 25만~60만 동 안팎 (가이드 기준), 팁 별도', 'City spas: about 200,000 to 450,000 dong for 60 minutes of hot stone, 250,000 to 600,000 dong for 90 minutes (from a guide), tip extra')),
 place("spa","스파 · 시내","Spa · City","제이 스파","J Spa",
  "시내 스파 중 구글맵 리뷰가 가장 많은 곳 가운데 하나(1만 6천 개 넘음). 핫스톤과 아로마 마사지가 인기입니다. 10:00~22:00. 당일 예약이 되기도 하지만 미리 예약하는 것이 좋습니다.",
  "One of the most-reviewed spas in the city (over 16,000 Google reviews). Hot stone and aroma massages are popular. 10:00 to 22:00. Same-day booking is sometimes possible, but booking ahead is safer.","J SPA 62 Đống Đa Nha Trang",
  menu=("핫스톤 마사지, 아로마 마사지","Hot stone massage, aroma massage"),vn="J SPA, 62 Đống Đa",price=('시내 스파 핫스톤 60분 20만~45만 동, 90분 25만~60만 동 안팎 (가이드 기준), 팁 별도', 'City spas: about 200,000 to 450,000 dong for 60 minutes of hot stone, 250,000 to 600,000 dong for 90 minutes (from a guide), tip extra')),
 place("spa","스파 · 시내","Spa · City","카사 스파","Casa Spa",
  "마사지와 네일을 같이 받을 수 있는 스파. 발 마사지, 페디큐어, 네일아트 후기가 많습니다. 롯데마트 쪽 훙브엉 길에 있습니다. 10:00부터 엽니다.",
  "A spa where you can get a massage and nails done in one visit. Reviews often mention foot massage, pedicures and nail art. On Hung Vuong street, toward Lotte Mart. Opens at 10:00.","CASA SPA Hùng Vương Nha Trang",
  menu=("마사지, 발 마사지, 네일","Massage, foot massage, nails"),vn="CASA SPA, Hùng Vương"),
 place("spa","네일 · 시내","Nails · City","코코네일앤스파","Coco Nail & Spa",
  "가격이 좋은 네일 가게. 아이 네일도 많이 하는 곳이고, 13살은 보통 어른 젤 가격을 받습니다. 네일 받는 동안 옆에서 발마사지를 받을 수 있습니다. 카카오톡으로 예약하고 한국어가 조금 통한다는 후기가 있습니다.",
  "Good-value nail salon that does a lot of kids' nails; a 13-year-old usually pays the adult gel price. Others can have a foot massage alongside. Bookings by KakaoTalk, and some Korean is spoken, reviewers say.","COCO NAIL&SPA 108 Hồng Bàng Nha Trang",
  menu=("젤 컬러, 네일 아트, 발마사지","Gel color, nail art, foot massage"),vn="COCO NAIL&SPA, 108 Hồng Bàng",price=("젤 컬러 18만 동(2컬러까지), 아트 무제한 55만 동, 발마사지 60분 22만 동","Gel color 180,000 dong (up to 2 colors), unlimited art 550,000, foot massage 60 min 220,000")),
 place("spa","네일 · 시내","Nails · City","루나스파앤네일","Luna Spa & Nail",
  "네일과 전신 마사지를 한 곳에서 받을 수 있습니다. 아이 마사지 메뉴도 있어 어른과 아이가 같이 가기 좋습니다. 깜란 리조트 픽업이 된다고 하는데, 미아 리조트까지 오는지는 먼저 물어봐야 합니다.",
  "Nails and full-body massage in one place, with a kids' massage menu too, so adults and children can go together. They say they pick up from Cam Ranh resorts; ask first whether that includes Mia.","LUNA SPA & NAIL 06 Ngô Đức Kế Nha Trang",
  menu=("젤 네일, 전신 마사지, 아이 마사지","Gel nails, full-body massage, kids' massage"),vn="Luna Spa & Nail, 06 Ngô Đức Kế",price=("젤 45만 동","Gel 450,000 dong")),
 place("spa","헤드스파 · 시내","Head spa · City","스파럭스","Spa Lux",
  "한국인이 운영하는 곳으로 네일과 헤드스파를 같이 합니다. 베트남식 헤드스파는 누워서 허브 샴푸, 두피 마사지, 얼굴 클렌징·팩, 목·어깨 마사지까지 받는 것입니다. 수영한 날이나 마지막 날에 좋습니다.",
  "Korean-run, doing both nails and head spa. A Vietnamese head spa means lying back for an herbal shampoo, scalp massage, face cleanse and mask, and a neck and shoulder massage. Nice after a swim or on the last day.","Spa Lux 73/12 Trần Quang Khải Nha Trang",
  menu=("헤드스파, 네일","Head spa, nails"),vn="Spa Lux, 73/12 Trần Quang Khải"),
 place("spa","헤드스파 · 시내","Head spa · City","스파럭스 라이트","Spa Lux Lite",
  "스파럭스의 헤드스파 매장. 한국어로 안내받을 수 있습니다.",
  "Spa Lux's head spa branch, with Korean-speaking staff.","Spa Lux Lite 172/23 Bạch Đằng Nha Trang",
  vn="Spa Lux Lite, 172/23 Bạch Đằng",price=("헤드스파 60분 28만 동","Head spa 60 min 280,000 dong")),
 place("spa","헤드스파 · 시내","Head spa · City","갈리나 호텔 스파","Galina Hotel Spa",
  "호텔 안의 스파로, 헤드스파 메뉴가 있습니다.",
  "A hotel spa with a head spa menu.","Galina Hotel & Spa 31 Hùng Vương Nha Trang",
  vn="Galina Hotel & Spa, 31 Hùng Vương",price=("헤드스파 60분 31.9만 동, 90분 시그니처 44.9만 동","Head spa 60 min 319,000 dong, 90-min signature 449,000")),
 place("spa","이발소 · 시내","Barber · City","그린 이발소","Green Barbershop",
  "베트남식 이발소. 남자들은 머리 감기와 함께 귀 청소, 면도까지 받을 수 있습니다.",
  "A Vietnamese-style barber. Men can add ear cleaning and a shave to the hair wash.","그린 이발소 89C Bạch Đằng Nha Trang",
  menu=("머리 감기, 귀 청소, 면도","Hair wash, ear cleaning, shave"),vn="89C Bạch Đằng"),
 place("spa","이발소 · 시내","Barber · City","나트랑이발관","Nha Trang Barbershop (Korean-run)",
  "한국식 이발소. 머리 감기와 함께 귀 청소, 마사지를 받을 수 있습니다. 구글맵에서 '나트랑이발관2호점'(140 Bạch Đằng)으로 나옵니다.",
  "A Korean-style barbershop offering a hair wash with ear cleaning and massage. Listed on Google Maps as the second branch at 140 Bach Dang.","나트랑이발관2호점 140 Bạch Đằng Nha Trang",
  menu=("머리 감기, 귀 청소, 마사지","Hair wash, ear cleaning, massage"),vn="140 Bạch Đằng"),
 place("spa","스파 · 숙소 근처·깜란","Spa · Near the resort, Cam Ranh","오션스파 깜란","Ocean Spa Cam Ranh",
  "숙소에서 가장 가까운 스파. 깜란 지역 무료 셔틀이 있습니다.",
  "The closest spa to the resort, with a free shuttle around Cam Ranh.","Ocean Spa Cam Ranh",
  price=("오전 10~12시에 2명 이상이면 할인, 90분 50만 동 안팎","Discount for two or more between 10:00 and 12:00, about 500,000 dong for 90 minutes"),vn="Ocean Spa Cam Ranh"),
 place("spa","스파 · 숙소 근처·깜란","Spa · Near the resort, Cam Ranh","칼라 스파","Cala Spa",
  "숙소와 같은 해안 쪽 골든베이에 있는 스파. 전신·발 마사지, 어린이 마사지, 네일을 합니다. 무료 픽업이 있고 카카오톡(ID: Calaspa)으로 예약할 수 있습니다. 픽업이 되는 곳인지는 예약할 때 확인하세요. 구글맵 평점 4.9(리뷰 1,400개 넘음). 09:00~22:00. 시내 레타인똔 길의 Calla Spa와는 다른 곳입니다.",
  "A spa in Golden Bay, on the same coast as the resort. Body, foot and kids' massage, plus nails. Free pickup is offered, and you can book on KakaoTalk (ID: Calaspa). Check when booking that they pick up from the resort. Rated 4.9 on Google with over 1,400 reviews. 9:00 to 22:00. Not the same place as Calla Spa on Le Thanh Ton street in the city.","Cala Spa Golden Bay D17 Nguyễn Tất Thành Cam Lâm",
  menu=("전신 마사지, 발 마사지, 어린이 마사지, 네일","Body massage, foot massage, kids' massage, nails"),vn="Cala Spa, Golden Bay, Lô D17 Nguyễn Tất Thành",price=("기본 전신 60분 37만 동, 90분 53만 동. 발 60분 37만 동. 어린이 60분 33만 동 (홈페이지 기준)","Basic body 60 min 370,000 dong, 90 min 530,000. Foot 60 min 370,000. Kids 60 min 330,000 (from their website)")),
 place("food","베트남 음식 · 숙소 근처·깜란","Vietnamese · Near the resort, Cam Ranh","엠어이 깜란","Em Oi Cam Ranh",
  "한국인이 운영하는 베트남 식당. 향신료가 강하지 않고 자리가 넓습니다. 픽업이 없어 Grab으로 가야 합니다.",
  "A Korean-run Vietnamese restaurant. Mild seasoning and plenty of room. No pickup service, so take a Grab.","Nhà Hàng Hải Sản Em Ơi Cam Ranh",menu=("반쎄오, 매운 곱창 쌀국수, 분짜","Banh xeo (crispy pancake), spicy tripe pho, bun cha"),vn="Nhà Hàng Hải Sản Em Ơi",price=("메뉴당 10만~20만 동","100,000 to 200,000 dong per dish")),
 place("food","해산물 · 숙소 근처·깜란","Seafood · Near the resort, Cam Ranh","몽억","Mong Uoc",
  "수조에서 고르는 해산물과 숯불구이. 에어컨 룸이 있고 카드와 원화도 받습니다. 카카오톡으로 픽업을 예약할 수 있는데, 우리 숙소까지 오는지 먼저 물어보세요.",
  "Tank seafood and charcoal grill. Air-conditioned rooms, and cards are accepted. Pickup can be booked by KakaoTalk; ask first whether they come to our resort.","Mong Uoc seafood restaurant Cam Ranh",
  menu=("치즈 랍스터, 숯불 해산물 구이","Cheese lobster, charcoal-grilled seafood"),vn="Hải sản Mộng Ước (Mong Uoc)"),
 place("food","해산물 · 숙소 근처·깜란","Seafood · Near the resort, Cam Ranh","쏨비엔","Xom Bien",
  "수조에 가격이 적혀 있어 여럿이 가도 계산이 편합니다.",
  "Prices are posted on the tanks, which keeps the bill simple for a big group.","Xom Bien seafood restaurant Cam Ranh",vn="Hải sản Xóm Biển (Xom Bien)"),
 place("food","해산물 · 숙소 근처·깜란","Seafood · Near the resort, Cam Ranh","타오티엔","Thao Thien",
  "바로 옆에 K마트가 있어 식사와 장보기를 한 번에 할 수 있습니다.",
  "There is a K-Mart next door, so one trip covers a meal and groceries.","Thao Thien seafood restaurant Cam Ranh",vn="Thao Thien"),
 place("food","베트남 음식 · 시내","Vietnamese · City","촌촌킴","Chuon Chuon Kim",
  "한국인 입맛에 잘 맞는 베트남 가정식. 붐비는 시간에는 대기가 길어서 에어컨 있는 3층을 예약하는 편이 좋습니다.",
  "Vietnamese home cooking that suits Korean tastes. Lines get long at peak hours, so reserve the air-conditioned third floor.","Cơm Nhà Chuồn Chuồn Kim Nha Trang",menu=("돼지갈비찜, 모닝글로리 볶음, 갈릭버터새우","Braised pork ribs, stir-fried morning glory, garlic butter shrimp"),vn="Cơm Nhà Chuồn Chuồn Kim",price=("1인 20만~30만 동 안팎 (약 1만~1만 7천 원)","Around 200,000 to 300,000 dong per person (about 8 to 12 US dollars)")),
 place("food","베트남 음식 · 시내","Vietnamese · City","엇히엠","Ot Hiem",
  "25일 저녁 7시에 가는 곳. 뚝배기 밥(껌니에우)과 여러 요리를 나눠 먹는 베트남 식당입니다. 시내에 지점이 더 있어서 주소를 확인하고 가세요. 우리가 가는 곳은 43 Nguyễn Thị Minh Khai입니다. 매일 08:00~22:00.",
  "Our dinner place on Dec 25 at 7 pm. A Vietnamese restaurant with clay-pot rice and dishes to share. There is another branch in the city, so check the address: ours is 43 Nguyễn Thị Minh Khai. Daily 08:00 to 22:00.","Ớt Hiểm 43 Nguyễn Thị Minh Khai Nha Trang",
  menu=("뚝배기 밥, 파인애플 볶음밥, 게살 찐밥, 반쎄오, 분짜","Clay-pot rice, pineapple fried rice, steamed rice with crab, banh xeo, bun cha"),vn="Ớt Hiểm, 43 Nguyễn Thị Minh Khai",price=("1인 10만~30만 동 안팎 (여행 사이트 기준)","Around 100,000 to 300,000 dong per person (from a travel site)")),
 place("food","베트남 음식 · 시내","Vietnamese · City","덴롱도","Den Long Do",
  "호이안풍 인테리어의 베트남 음식점.",
  "A Vietnamese restaurant with Hoi An-style decor.","Den Long Do Restaurant Nha Trang",menu=("해산물 뚝배기, 전골, 베트남식 커리","Seafood clay pot, hot pot, Vietnamese curry"),vn="Nhà hàng Đèn Lồng Đỏ",price=("확인 중입니다.","Still checking.")),
 place("food","해산물 · 시내","Seafood · City","빈산","Vinh Xanh seafood",
  "수조에서 해산물을 고르는 시내 식당. 주문 전에 무게를 확인해 주고, 직원이 새우와 랍스터 살을 발라 줍니다.",
  "A city restaurant where you pick seafood from the tanks. They show you the weight before you order, and staff shell the shrimp and lobster for you.","Nhà hàng Vịnh Xanh Nha Trang",
  menu=("버터갈릭 랍스터 구이, 맛조개 모닝글로리 볶음, 해물라면","Butter garlic grilled lobster, razor clams with morning glory, seafood ramen"),vn="Nhà hàng Vịnh Xanh",price=("버터갈릭 랍스터 700g이 약 8만~9만 원. 해산물은 무게에 따라 달라집니다.","Butter garlic lobster (700 g) is roughly 60 to 65 US dollars. Seafood is priced by weight.")),
 place("food","해산물 · 시내","Seafood · City","목 해산물 식당","Moc Seafood",
  "한국인이 많이 찾는 해산물 식당. 한국어 주문이 되고 카카오톡으로 예약합니다. 에어컨이 있는 2층은 예약이 필요합니다. 무게당 가격을 먼저 확인하세요.",
  "A seafood restaurant popular with Korean visitors. You can order in Korean and reserve by KakaoTalk. The air-conditioned second floor needs a reservation. Check the price by weight first.","Moc Seafood Nha Trang",
  menu=("크레이피시(베트남식 랍스터), 새우, 조개 요리","Crayfish (Vietnamese-style lobster), shrimp, clam dishes"),vn="Mộc Quán",price=("1인 20만~30만 동부터. 랍스터 세트는 1인 110만 동 안팎.","From 200,000 to 300,000 dong per person. A lobster feast is about 1,100,000 dong per person.")),
 place("food","해산물 · 시내","Seafood · City","타잉스엉","Thanh Suong",
  "시내 해산물 식당 가운데 숙소에서 가장 가깝습니다.",
  "The closest of the city seafood restaurants to our resort.","Hai san Thanh Suong Nha Trang",vn="Hải sản Thanh Sương",
  price=("세트 1인 15만~18만 동","Set menus 150,000 to 180,000 dong per person")),
 place("food","해산물 · 시내","Seafood · City","라라 씨푸드","Lala Seafood",
  "에어컨이 있는 새 해산물 식당. 랍스터, 맛조개, 타이거 새우가 많이 언급됩니다. 2층에도 자리가 있습니다. 10:00부터 엽니다.",
  "A newer seafood restaurant with air conditioning. Reviews often mention lobster, razor clams and tiger prawns. There is also seating upstairs. Opens at 10:00.","Lala seafood Nha Trang 109B Hồng Bàng",
  menu=("랍스터, 맛조개, 타이거 새우","Lobster, razor clams, tiger prawns"),vn="Lala Seafood, 109B Hồng Bàng"),
 place("food","해산물 · 시내","Seafood · City","JJ 씨푸드","JJ Seafood",
  "한국 여행객이 많이 가는 해산물 식당. 솔티드 에그 크랩(소금 계란 노른자 소스 게 요리)이 유명합니다. 해산물은 무게로 값을 매기니 주문 전에 kg당 가격을 물어보세요. 10:00부터 엽니다.",
  "A seafood restaurant popular with Korean travellers, known for salted-egg crab. Seafood is priced by weight, so ask the price per kg before ordering. Opens at 10:00.","Nhà hàng hải sản JJ Seafood 20 Nguyễn Thiện Thuật Nha Trang",
  menu=("솔티드 에그 크랩, 맛조개, 가재","Salted-egg crab, razor clams, crayfish"),vn="Nhà hàng hải sản JJ Seafood, 20 Nguyễn Thiện Thuật",
  price=("가재 0.7kg 약 140만 동 (블로그 기준), 해산물은 무게로 계산","Crayfish about 1,400,000 dong for 0.7 kg (from a blog); seafood is priced by weight")),
 place("food","해산물 · 시내","Seafood · City","동하이 씨푸드","Dong Hai Seafood",
  "구글맵 평점이 아주 높은 해산물 식당. 치즈 랍스터가 대표 메뉴입니다. 아만 스파와 같은 또히엔타잉 길에 있습니다. 11:00부터 엽니다.",
  "A seafood restaurant with a very high Google rating. Cheese lobster is the signature dish. On To Hien Thanh street, the same street as Aman Heritage Spa. Opens at 11:00.","Nhà Hàng Hải Sản Đông Hải 24 Tô Hiến Thành Nha Trang",
  menu=("치즈 랍스터, 맛조개, 새우","Cheese lobster, razor clams, prawns"),vn="Nhà Hàng Hải Sản Đông Hải, 24 Tô Hiến Thành"),
 place("food","베트남 음식 · 시내","Vietnamese · City","마담프엉","Madam Phuong",
  "깔끔하고 분위기 좋은 베트남 가정식 식당. 반쎄오가 특히 유명하고, 에어컨이 나와 가족이 함께 가기 편합니다. 저녁 시간에는 음식이 늦게 나올 수 있어요.",
  "A clean, pleasant Vietnamese restaurant known for its banh xeo. Air-conditioned and easy for a family meal. Food can be slow at dinner peak.","Madam Phuong Nha Trang",vn="Madam Phương",
  menu=("반쎄오 (베트남식 부침개), 숯불 고기 쌀국수, 쌀국수","Banh xeo (crispy Vietnamese pancake), grilled pork with rice noodles, pho"),price=("반쎄오 약 12만 동 (약 6,500원). 로컬 식당보다는 조금 비싼 편","Banh xeo about 120,000 dong (about 5 US dollars). A bit pricier than street stalls")),
 place("food","넴느엉 · 시내","Nem nuong · City","넴느엉 당반꾸옌","Nem Nuong Dang Van Quyen",
  "나트랑 대표 음식 넴느엉 전문점. 숯불 돼지고기를 채소와 함께 라이스페이퍼에 싸 먹습니다.",
  "The go-to place for nem nuong, Nha Trang's signature dish: charcoal-grilled pork rolled in rice paper with herbs.","Nem Nuong Dang Van Quyen Nha Trang",vn="Nem nướng Đặng Văn Quyên",
  badge=BIB,menu=("넴느엉 세트","Nem nuong set"),price=("세트 5만~13만 동","Sets 50,000 to 130,000 dong")),
 place("food","어묵 국수 · 시내","Fish-cake noodles · City","분짜까 응우옌로안","Bun Ca Nguyen Loan",
  "아침에 먹는 생선어묵 국수. 국물이 담백합니다.",
  "Fish-cake noodle soup for breakfast, with a light broth.","Bun Ca Nguyen Loan Nha Trang",vn="Bún cá Nguyên Loan",
  badge=BIB,menu=("분짜까 (생선어묵 국수)","Bun cha ca (fish-cake noodle soup)"),price=("한 그릇 3.5만~4.5만 동","35,000 to 45,000 dong a bowl")),
 place("food","어묵 국수 · 시내","Fish-cake noodles · City","하이까","Hai Ca",
  "현지 사람이 많은 오징어어묵·생선어묵 쌀국수 집. 국물이 시원하고 아침부터 밤까지 엽니다. 가까이에 2호점도 있습니다.",
  "A busy local spot for squid-cake and fish-cake noodle soup with a clean, light broth. Open from breakfast to late evening, with a second branch a short walk away.","Quán Bánh Canh Bún Cá Hai Cá Nha Trang",vn="Quán Bánh Canh - Bún Cá Hai Cá",
  menu=("오징어어묵 쌀국수 (분짜므억), 생선어묵 쌀국수","Squid-cake noodle soup (bun cha muc), fish-cake noodle soup"),price=("한 그릇 약 5만~6.5만 동 (약 3,000~3,500원)","About 50,000 to 65,000 dong a bowl (2 to 3 US dollars)")),
 place("food","쌀국수 · 시내","Pho · City","포한푹 (뚝배기 쌀국수)","Pho Hanh Phuc (clay-pot pho)",
  "나트랑에서 가장 유명한 뚝배기 쌀국수 집. 펄펄 끓는 뚝배기에 국물이 나오고, 면과 소고기는 따로 나와 샤부샤부처럼 넣어 먹습니다. 국물이 끝까지 뜨겁고 맑아 한국 사람 입맛에도 잘 맞아요. 숙주와 채소는 테이블에서 마음껏 덜어 먹습니다. 현금만 받습니다.",
  "Nha Trang's best-known clay-pot pho. The broth comes boiling in a clay pot, with noodles and beef on the side to add yourself, like hot pot. The clear broth stays hot to the end. Bean sprouts and herbs are on the table. Cash only.","Phở Hạnh Phúc 19 Ngô Gia Tự Nha Trang",badge=BIB,vn="Phở Hạnh Phúc",
  menu=("뚝배기 쌀국수, 사태 추가 쌀국수","Clay-pot pho, or with extra beef shank"),price=("한 그릇 7.5만 동, 사태 추가 8.5만 동 (약 4,000~4,600원). 매일 06:00~21:00","75,000 dong a bowl, 85,000 with extra shank (about 3 US dollars). Daily 06:00 to 21:00")),
 place("snack","반미 · 시내","Banh mi · City","반미판","Banh Mi Phan",
  "여행자들이 많이 찾는 반미 가게. 포장해서 들고 먹기 좋습니다.",
  "A banh mi shop popular with travelers. Easy to take away.","Bánh Mì Phan Nha Trang",
  menu=("고기 반미, 치즈를 넣은 반미","Meat banh mi, banh mi with cheese"),vn="Bánh Mì Phan",price=("1개 3만~4만 동 (약 1,500~2,000원)","30,000 to 40,000 dong each (under 2 US dollars)")),
 place("snack","반미 · 시내","Banh mi · City","반미비엣","Banh Mi Viet",
  "새로 연 반미 가게. 저녁에 불을 밝힌 가게 분위기가 좋습니다.",
  "A newer banh mi shop that looks lovely lit up in the evening.","Bánh Mì Việt Nha Trang",vn="Bánh Mì Việt",
  menu=("소고기 볶음 치즈 반미","Stir-fried beef and cheese banh mi"),price=("메뉴판 기준 1개 4만~8.5만 동","40,000 to 85,000 dong each on the menu")),
 place("snack","간식 · 시내","Snack · City","척칩 (고구마 튀김)","Chuc Chip (sweet potato fries)",
  "가늘게 튀긴 고구마에 치즈 가루나 매실 가루를 흔들어 묻혀 주는 간식 가게. 오후 2시쯤 문을 열고, 저녁에 줄이 깁니다. 작은 크기는 정말 작아요.",
  "Thin sweet potato fries shaken with cheese or salted apricot powder. Opens around 2 pm and gets a queue in the evening. The small size is really small.","Khoai Lang Lắc Chúc Chíp 58 Võ Trứ Nha Trang",vn="Khoai Lang Lắc Chúc Chíp",
  menu=("치즈 맛, 매실 맛, 반반","Cheese, salted apricot, or half and half"),price=("크기별 1.2만~2.2만 동 (약 700~1,200원)","12,000 to 22,000 dong by size (under 1 US dollar)")),
 place("snack","빙수 · 시내","Bingsu · City","더빙빙 (망고빙수)","The Bing Bing (mango bingsu)",
  "냉동이 아닌 생망고를 듬뿍 올린 빙수 가게. 팥빙수도 있습니다. 하나를 여럿이 나눠 먹기 좋아요.",
  "A bingsu shop that tops shaved ice with fresh, not frozen, mango. Red bean bingsu too. One bowl is easy to share.","The Bing Bing 120 Bạch Đằng Nha Trang",vn="The Bing Bing",
  menu=("생망고 빙수, 팥빙수","Fresh mango bingsu, red bean bingsu"),price=("빙수 약 12만~21만 동 (크기·종류에 따라)","Bingsu about 120,000 to 210,000 dong, by size and kind")),
 place("snack","카페·동물 · 시내","Cafe and animals · City","카피바라 카페","Capybara Cafe",
  "카피바라가 돌아다니는 실내 카페. 기니피그나 토끼를 테이블로 데려다주고, 먹이를 줄 수 있습니다. 예약은 안 되고 현장 접수만 받아요. 오후에는 기다릴 수 있어 오전이 한가합니다. 아이들 색칠 놀이는 따로 돈을 받습니다.",
  "An indoor cafe where capybaras roam free. Staff bring guinea pigs or rabbits to your table, and you can feed the animals. No bookings, walk-in only. Afternoons can mean a wait, so mornings are quieter. A coloring activity for kids costs extra.","Capybara Cafe 34 Âu Cơ Nha Trang",vn="Capybara Cafe",
  menu=("입장 + 동물 먹이, 음료 포함 입장","Entry with animal feed, or entry with feed and a drink"),price=("입장+먹이 7만 동, 음료까지 9만 동 (약 3,800~4,900원). 매일 08:00~21:30","70,000 dong with feed, 90,000 dong with a drink too (3 to 4 US dollars). Daily 08:00 to 21:30")),
 place("snack","과일 · 시내","Fruit · City","미미프루츠 (손질 과일)","MYMY Fruit (cut fruit)",
  "껍질을 벗기고 먹기 좋게 잘라 통에 담아 주는 과일 가게. 포크로 바로 먹을 수 있어 숙소에 사 가기 좋습니다. 더빙빙과 같은 박당 길에 있습니다. 12월에는 망고스틴이 제철이 아니라 없을 수 있습니다.",
  "A fruit shop that peels and cuts fruit into boxes, ready to eat with a fork. Handy to take back to the villa. On the same street as The Bing Bing. Mangosteen is out of season in December and may not be available.","MYMY FRUIT 148A Bạch Đằng Nha Trang",
  menu=("망고, 애플망고, 손질 과일 모둠","Mango, apple mango, mixed cut fruit"),vn="MYMY FRUIT, 148A Bạch Đằng",price=("망고 한 팩 9만 동 안팎 (블로그 기준), 매일 09:00~23:00","About 90,000 dong a box of mango (from a blog), daily 09:00 to 23:00")),
 place("snack","과일 · 시내","Fruit · City","65B 과일가게 (원조)","65B Fruit Shop (the original)",
  "쏨모이 시장 바로 앞 보쯔 거리의 과일 가게. 한국 여행객에게 '원조'로 알려진 곳으로, 망고·애플망고를 먹기 좋게 손질해 줍니다. 바로 옆 '65' 가게와 헷갈리기 쉬우니 간판의 65B를 확인하세요. 현금만 받습니다. 척칩(고구마 튀김)과 가까워 같이 들르기 좋습니다.",
  "A fruit shop on Vo Tru Street right by Xom Moi Market, known to Korean travellers as 'the original'. They cut mango and apple mango ready to eat. The shop next door is called '65', so look for 65B on the sign. Cash only. Close to Chuc Chip (sweet potato fries), so the two pair well.","65B Võ Trứ Nha Trang trái cây",
  menu=("애플망고, 망고, 손질 과일","Apple mango, mango, cut fruit"),vn="65B Đ. Võ Trứ",price=("애플망고 1kg 한 팩 6만 동쯤 (블로그 기준), 22:00까지","About 60,000 dong for a 1 kg pack of apple mango (from a blog), open until 22:00")),
 place("snack","카페 · 시내","Cafe · City","올라 카페","Ola Cafe",
  "분홍색 모로코풍 인테리어로 유명한 사진 찍기 좋은 카페. 사람이 적은 오전에 가면 좋습니다.",
  "A cafe known for its pink, Moroccan-style interior, popular for photos. Go in the morning when it is quieter.","Ola Cafe 31 Nguyễn Hữu Huân Nha Trang",
  menu=("코코넛 커피, 코코넛 칩","Coconut coffee, coconut chips"),vn="Ola Cafe, 31 Nguyễn Hữu Huân",price=("코코넛 커피 5.5만 동","Coconut coffee 55,000 dong")),
 place("snack","카페 · 시내","Cafe · City","솔 커피","Sol Coffee",
  "한옥 느낌의 인테리어로 한국 젊은 사람들에게 인기 있는 넓은 카페. 음료값이 싸고 티라미수 같은 디저트도 있습니다. 해변 쪽 시내 중심에서는 조금 안쪽에 있습니다.",
  "A spacious cafe with a Korean hanok-style feel, popular with young Korean visitors. Cheap drinks, and desserts such as tiramisu. A little inland from the beachfront city center.","Sol Coffee & Desserts 124 Nhị Hà Nha Trang",
  menu=("커피, 티라미수","Coffee, tiramisu"),vn="Sol Coffee & Desserts, 124 Nhị Hà",price=("음료 2.5만~4.5만 동, 매일 07:00~22:00","Drinks 25,000 to 45,000 dong, daily 07:00 to 22:00")),
 place("snack","카페 · 시내","Cafe · City","정글 커피","Jungle Coffee",
  "실내 정원처럼 꾸민 카페. 소금 크림 커피가 유명합니다.",
  "A cafe decorated like an indoor garden, known for its salted cream coffee.","Jungle Coffee Nha Trang 8 Lê Quý Đôn",
  menu=("솔티드 크림 커피, 스무디","Salted cream coffee, smoothies"),vn="Jungle Coffee, 8 Lê Quý Đôn"),
 place("snack","카페 · 시내","Cafe · City","CCCP 커피","CCCP Coffee",
  "콩카페와 함께 많이 가는 나트랑 현지 카페 체인. 시내에 세 곳 있습니다: 22 Tô Hiến Thành(1호점, 줄이 길 수 있음), 112 Hồng Bàng, 골드코스트몰 안(롯데마트와 같은 건물). 밖에서 산 반미를 가져가 먹어도 된다고 합니다. 손님이 많아 시끄러울 수 있고, 현금을 챙기면 편합니다.",
  "A local Nha Trang cafe chain, as popular as Cong Caphe. Three branches in the city: 22 To Hien Thanh (the first one, can have a line), 112 Hong Bang, and inside Gold Coast Mall (same building as Lotte Mart). You can reportedly bring in a banh mi bought elsewhere. It can be busy and loud, and cash is easier.","CCCP Coffee Nha Trang",
  menu=("코코넛 커피, 망고 스무디","Coconut coffee, mango smoothie"),vn="CCCP Coffee",price=("한 잔 4만~6만 동 안팎, 06:00~23:00 (가기 전 확인)","About 40,000 to 60,000 dong a drink, 06:00 to 23:00 (check before going)")),
 place("snack","카페 · 시내","Cafe · City","P2 카페","P2 Cafe",
  "깔끔하고 단정한 분위기의 카페. 크림 라테와 코코넛 커피가 맛있다는 후기가 많고, 망고 스무디도 인기입니다. 롯데마트 쪽 훙브엉 길에 있습니다. 22:00까지.",
  "A neat, minimalist cafe. Reviews praise the cream latte and coconut coffee, and the mango smoothie is popular too. On Hung Vuong street, toward Lotte Mart. Open until 22:00.","P2 Café 3 Hùng Vương Nha Trang",
  menu=("크림 라테, 코코넛 커피, 망고 스무디","Cream latte, coconut coffee, mango smoothie"),vn="P2 Café, 3 Hùng Vương"),
 place("snack","카페 · 시내","Cafe · City","콩카페","Cong Caphe",
  "코코넛 커피로 유명한 베트남 카페 체인. 시내 구경하다 쉬어 가기 좋습니다.",
  "A Vietnamese cafe chain famous for coconut coffee. A good rest stop while walking around the city.","Cộng Cà Phê Nha Trang",
  menu=("코코넛 커피, 코코넛 스무디, 연유 커피","Coconut coffee, coconut smoothie, coffee with condensed milk"),vn="Cộng Cà Phê",price=("코코넛 커피 5만~7만 동 (약 3,000~3,500원)","Coconut coffee 50,000 to 70,000 dong (about 2 to 3 US dollars)")),
 place("shop","시장 · 시내","Market · City","쏨모이 시장","Xom Moi Market",
  "현지 사람들이 장 보는 시장으로, 나트랑에서 과일 종류가 가장 많고 값이 쌉니다. 망고, 람부탄, 용과, 코코넛, 잭프루트. 아침에 가장 활기차고, 담시장에서 걸어서 10분쯤입니다. 작은 가게는 현금만 받는 곳이 많습니다.",
  "Where locals shop, with the widest choice of fruit in Nha Trang at the lowest prices: mango, rambutan, dragon fruit, coconut, jackfruit. Busiest in the morning, about a 10-minute walk from Dam Market. Many small stalls take cash only.","Chợ Xóm Mới Nha Trang",
  vn="Chợ Xóm Mới (Ngô Gia Tự)",price=("06:00~17:00쯤","Roughly 06:00 to 17:00")),
 place("shop","시장 · 시내","Market · City","담시장","Dam Market",
  "현지 재래시장. 건어물, 커피, 캐슈넛, 말린 망고, 원피스, 라탄백. 처음에 2~3배를 부르니 부른 값의 40~50%부터 흥정하세요. 오전이 좋습니다.",
  "A local market. Dried seafood, coffee, cashews, dried mango, dresses, rattan bags. Opening prices are two to three times too high, so start at 40 to 50% of the asking price. Mornings are best.","Chợ Đầm Nha Trang",vn="Chợ Đầm"),
 place("shop","기념품 · 시내","Souvenirs · City","엘스토어","L Store",
  "기념품 가게. 망고 커피처럼 선물하기 좋은 베트남 커피와 간식을 삽니다. 또히엔타잉 길에 있어 시내 해산물 식당과 가깝습니다. 20:30까지.",
  "A souvenir shop. Good for gift-ready Vietnamese coffee such as mango coffee, and snacks. On To Hien Thanh street, near the city seafood restaurants. Open until 20:30.","L STORE 37 Tô Hiến Thành Nha Trang",
  menu=("망고 커피, 커피, 간식","Mango coffee, coffee, snacks"),vn="L STORE, 37 Tô Hiến Thành"),
 place("shop","빵집 · 시내","Bakery · City","남프엉 (기념품 빵집)","Nam Phuong Bakery",
  "나트랑 기념품 과자로 이름난 빵집. 망고 펑리수와 코코넛 쿠키, 커피맛 코코넛칩을 상자나 봉지로 포장해 팔아 선물 사기 좋습니다.",
  "A bakery known for Nha Trang souvenir sweets: mango pineapple-style cakes, coconut cookies and coffee coconut chips, boxed or bagged for gifts.","Tiệm bánh Nam Phương 26 Tô Hiến Thành Nha Trang",
  vn="Tiệm bánh Nam Phương, 26 Tô Hiến Thành",menu=("망고 펑리수, 코코넛 쿠키 (Bánh dừa), 커피 코코넛칩","Mango pineapple-style cake, coconut cookies (banh dua), coffee coconut chips"),
  price=("코코넛 쿠키 1봉지 12만 동, 망고 펑리수 12개입 32만 동. 매일 09:00~22:00 (방문 전 구글맵 확인)","Coconut cookies 120,000 dong a bag, mango cakes 320,000 dong for 12. Daily 09:00 to 22:00 (check Google Maps first)")),
 place("shop","마트 · 시내","Supermarket · City","롯데마트 (골드코스트몰)","Lotte Mart (Gold Coast Mall)",
  "간식, 커피, 건과일, 기념품, 한국 식료품을 한 번에. 정찰제이고 카드가 됩니다. 빌라에서 마실 물과 음료도 여기서 사면 리조트보다 훨씬 쌉니다.",
  "Snacks, coffee, dried fruit, souvenirs and Korean groceries in one stop. Fixed prices and cards accepted. Water and drinks for the villa cost far less here than at the resort.","Lotte Mart Gold Coast Nha Trang",vn="Lotte Mart Gold Coast"),
]

import re as _re2
_rank={"see":0,"food":1,"snack":2,"spa":3,"shop":4}
places.sort(key=lambda h:_rank[_re2.search(r'data-c="(\w+)',h).group(1)])
days=[
 day("12/23","수","Wed",[li("ok","21:25 깜란 공항 도착 → 리조트 버스 → 22:30쯤 리조트 도착, 체크인","21:25 land at Cam Ranh → resort bus → arrive at the resort around 22:30, check in"),
   li("idea","도착하면 룸서비스가 끝난 시간입니다. 기내식을 든든히 드시고 간식을 챙기세요.","Room service will be closed by the time we arrive. Eat well on the plane and bring snacks.")]),
 day("12/24","목","Thu",[li("plan","느긋한 리조트 데이. 조식, 수영장, 빌라 풀","Easy resort day. Breakfast, pool, villa pool"),
   li("ok","18:30~21:30 크리스마스 이브 뷔페 디너. 리조트 Kitchen by the Sea. 맥주·소주 등 음료 모두 포함. 라이브 밴드, 테이블마다 랍스터 반 마리, 한 사람에 웰컴 칵테일 한 잔. 자세한 메뉴는 아직 몰라요","18:30 to 21:30 Christmas Eve buffet dinner at the resort's Kitchen by the Sea. All drinks included (beer, soju and more). Live band, half a lobster per table, one welcome cocktail per guest. The detailed menu isn't out yet"),
   li("idea","낮에 몇 명이 근처 마트에서 물과 간식 장보기","A few of us do a daytime run to a nearby mart for water and snacks")]),
 day("12/25","금","Fri",[li("plan","리조트에서 아침 식사","Breakfast at the resort"),
   li("plan","17:00 나트랑 대성당 크리스마스 미사","17:00 Christmas Mass at Nha Trang Cathedral"),
   li("plan","19:00 엇히엠(Ớt Hiểm, 43 Nguyễn Thị Minh Khai)에서 저녁 식사 후 리조트로 귀가","19:00 dinner at Ot Hiem (Ớt Hiểm, 43 Nguyễn Thị Minh Khai), then back to the resort"),
   li("idea","미사 전에 시내에서 장보기. 베트남은 성탄절이 공휴일이 아니라 가게가 정상 영업합니다.","Shopping in the city before Mass. Christmas is not a public holiday in Vietnam, so shops are open.")]),
 day("12/26","토","Sat",[li("free","정해진 일정 없음. 리조트에서 쉬어도 좋고, 쉬는 날 아이디어에서 골라도 됩니다.","Nothing fixed. Relax at the resort, or pick something from the rest-day ideas.")]),
 day("12/27","일","Sun",[li("plan","저녁 생신 파티. 빌라에서 In-Villa BBQ 저녁 식사로 시작하고, 식사 후 케이크 커팅과 소소한 가족 행사","Evening birthday party. It starts with an In-Villa BBQ dinner at the villa, then cake cutting and a small family program"),
   li("open","주일 미사는 토요일 17:00 특전미사와 일요일 09:50 영어 미사 중에서 정합니다.","Sunday Mass: to be chosen between the Saturday 17:00 vigil and the Sunday 09:50 English Mass.")]),
 day("12/28","월","Mon",[li("free","정해진 일정 없음. 리조트에서 쉬어도 좋고, 쉬는 날 아이디어에서 골라도 됩니다.","Nothing fixed. Relax at the resort, or pick something from the rest-day ideas.")]),
 day("12/29","화","Tue",[li("plan","아침 식사 후 11:00 가족 사진","11:00 family photos, after breakfast"),
   li("plan","12:00 머드스파로 이동. 13:00부터 약 3시간. <a class='in' href='#mudspa'>머드스파 준비물 보기</a>","12:00 leave for the mud spa. From 13:00, about 3 hours. <a class='in' href='#mudspa'>What to bring</a>"),
   li("plan","리조트로 복귀. 18:00 La Baia에서 가족 식사","Back to the resort. 18:00 family dinner at La Baia")]),
 day("12/30","수","Wed",[li("ok","12:00 체크아웃","12:00 check out"),
   li("ok","리조트에서 쉬실 분은 빌려 둔 작은 원베드룸 빌라로 이동","If you would like to rest at the resort, move to the small one-bedroom villa we have rented"),
   li("idea","공항 안 식당들은 맛이 없으므로 리조트에서 이른 저녁 식사를 하고 공항으로 출발","The airport restaurants aren't good, so have an early dinner at the resort before leaving for the airport"),
   li("open","20:00 리조트에서 공항으로 출발 (차량 예약 필요)","20:00 leave the resort for the airport (ride still to be booked)"),
   li("ok","23:05 깜란 출발 (KE 468)","23:05 depart Cam Ranh (KE 468)")]),
]

page=f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>나트랑 가족여행 안내</title>
<meta name="claude:search" content="2026년 12월 나트랑 가족여행 안내 페이지. 한국어와 영어로 볼 수 있다. 항공편, 공항 픽업, 리조트 정보, 날짜별 일정, 갈 곳과 식당 목록을 휴대폰에서 큰 글씨로 보고 장소마다 구글맵으로 연다. Nha Trang family trip guide, travel itinerary, trip planner.">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
/* 한 줄 계획: 한 손으로 넘겨 보는 좁은 세로 칼럼, 큰 글씨와 큰 버튼. 바다색 잉크 + 사탕수수 초록(Mia = 사탕수수). 상태는 색 알약으로. */
:root{{--bg:#ffffff;--surface:#f2f8fa;--ink:#10222b;--muted:#566a72;--line:#e1eaee;--accent:#0b6e8a;--accent-soft:#e4f2f6;--on:#ffffff;--hot:#b8432a;--hot-bg:#ffe9e2;--ok:#1f7a4a;--ok-bg:#dff3e8;--plan:#1b5fa8;--plan-bg:#e3eefb;--idea:#4f5a63;--idea-bg:#e9eef1;--open:#8a5000;--open-bg:#fdefd6;--ai:#c2410c;--on-ai:#ffffff;--display:"Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;--body:var(--display);--fs:16px}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{color-scheme:dark;--bg:#0b171c;--surface:#13252c;--ink:#e6f0f3;--muted:#9fb3ba;--line:#22383f;--accent:#5cc4e0;--accent-soft:#143440;--on:#06222b;--hot:#ffab94;--hot-bg:#3d221b;--ok:#7bd89a;--ok-bg:#173524;--plan:#8dbcf5;--plan-bg:#17293f;--idea:#b6bec9;--idea-bg:#262d33;--open:#f2c066;--open-bg:#3a2c0f;--ai:#fb923c;--on-ai:#2a1200}}}}
:root[data-theme="dark"]{{color-scheme:dark;--bg:#0b171c;--surface:#13252c;--ink:#e6f0f3;--muted:#9fb3ba;--line:#22383f;--accent:#5cc4e0;--accent-soft:#143440;--on:#06222b;--hot:#ffab94;--hot-bg:#3d221b;--ok:#7bd89a;--ok-bg:#173524;--plan:#8dbcf5;--plan-bg:#17293f;--idea:#b6bec9;--idea-bg:#262d33;--open:#f2c066;--open-bg:#3a2c0f;--ai:#fb923c;--on-ai:#2a1200}}
:root.big{{--fs:19px}}
:root.en .ko,:root:not(.en) .en{{display:none}}
*{{box-sizing:border-box}}
html{{font-size:var(--fs);scroll-behavior:smooth;scroll-padding-top:12px}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);line-height:1.65;letter-spacing:-.01em;-webkit-text-size-adjust:100%;overflow-wrap:anywhere}}
main,header.top{{max-width:580px;margin:0 auto;padding:0 16px}}
h1,h2{{font-family:var(--display);font-weight:600;letter-spacing:-.03em;text-wrap:balance;margin:0}}
h2{{font-size:1.5rem;margin:2.4rem 0 .8rem}}
h3{{font-size:1.05rem;font-weight:600;margin:0}}
p{{margin:0}}
a{{color:var(--accent)}}
a.in{{font-weight:600;text-underline-offset:3px}}
.card:target{{outline:3px solid var(--accent);outline-offset:2px}}
a:focus-visible,button:focus-visible{{outline:3px solid var(--accent);outline-offset:2px}}
.card{{background:var(--surface);border:0;border-radius:16px;padding:16px}}
.stack{{display:flex;flex-direction:column;gap:12px}}
.muted{{color:var(--muted);font-size:.92rem}}
.pill{{display:inline-block;font-size:.8rem;font-weight:600;padding:2px 10px;border-radius:999px;white-space:nowrap}}
.pill.ok{{color:var(--ok);background:var(--ok-bg)}}.pill.plan{{color:var(--plan);background:var(--plan-bg)}}.pill.idea,.pill.free{{color:var(--idea);background:var(--idea-bg)}}.pill.open{{color:var(--open);background:var(--open-bg)}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:14px}}
.stackbtns{{display:flex;flex-direction:column;gap:8px;margin-top:14px}}
.btn.alt{{background:var(--accent-soft);color:var(--accent)}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:10px 16px;border-radius:12px;background:var(--accent);color:var(--on);font-weight:600;font-size:.95rem;text-decoration:none;border:0;font-family:inherit;cursor:pointer}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}html{{scroll-behavior:auto}}}}
</style>
</head>
<body>

<style>
.bar{{max-width:580px;margin:0 auto;padding:12px 16px 0;display:flex;gap:8px;justify-content:space-between;flex-wrap:wrap}}
.seg{{display:inline-flex;gap:2px;padding:3px;background:var(--surface);border-radius:14px}}
.seg button,.ghost{{min-height:44px;padding:0 14px;border:0;border-radius:11px;background:transparent;color:var(--muted);font:600 .92rem var(--body);cursor:pointer}}
.seg button[aria-pressed="true"]{{background:var(--bg);color:var(--accent);box-shadow:0 1px 3px rgba(0,0,0,.12)}}
.ghost{{min-height:50px;background:var(--surface);color:var(--accent);border-radius:14px}}.ghost[aria-pressed="true"]{{background:var(--accent);color:var(--on)}}
header.top{{padding-top:18px}}
.top .kicker{{font-size:.88rem;font-weight:600;color:var(--accent)}}
.top h1{{font-size:1.9rem;line-height:1.25;margin:.25rem 0 .4rem}}
.honor{{font-family:var(--display);font-size:1.05rem;font-weight:600;color:var(--accent);margin-bottom:.6rem}}
.kickrow{{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}}.kickrow .kicker{{margin:0}}.top .lead{{margin:0 0 .2rem}}
#dday{{display:inline-block;font-weight:600;font-size:.9rem;padding:4px 12px;border-radius:999px;background:var(--ok-bg);color:var(--ok)}}#dday:empty{{display:none}}
.mapbtn{{margin:12px 6px 0 0;min-height:48px;padding:0 16px;display:inline-flex;align-items:center;gap:6px;border-radius:999px;background:var(--accent-soft);color:var(--accent);font-weight:600;font-size:.95rem;text-decoration:none;white-space:nowrap}}
nav.tabs{{background:var(--bg);border-bottom:1px solid var(--line);margin-top:14px}}
nav.tabs div{{max-width:580px;margin:0 auto;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;padding:10px 16px 16px}}
.totop{{position:fixed;right:14px;bottom:18px;z-index:6;min-height:48px;padding:0 16px;display:inline-flex;align-items:center;border-radius:999px;background:var(--accent);color:var(--on);font-weight:600;font-size:.95rem;text-decoration:none;box-shadow:0 4px 14px rgba(11,110,138,.3)}}
nav.tabs a{{min-height:44px;display:flex;align-items:center;justify-content:center;text-align:center;padding:4px 6px;line-height:1.25;border-radius:12px;background:var(--accent-soft);color:var(--accent);text-decoration:none;font-weight:600;font-size:.88rem}}
</style>
<div class="bar">
  <div class="seg" role="group" aria-label="언어 Language">
    <button type="button" id="langKo" aria-pressed="true" lang="ko">한국어</button>
    <button type="button" id="langEn" aria-pressed="false" lang="en">English</button>
  </div>
</div>
<header class="top">
  <div class="kickrow"><p class="kicker">{t("2026.12.23 수 ~ 12.30 수 · 7박","Dec 23–30, 2026 · 7 nights")}</p><span id="dday" aria-live="polite"></span></div>
  <h1>{t("나트랑 가족여행 안내","Nha Trang family trip guide")}</h1>
  <p class="muted lead">{t("항공편, 숙소, 일정, 갈 곳을 한 페이지에 모았습니다.","Flights, the resort, the daily plan and places to go, all on one page.")}</p>
  <a class="mapbtn" href="{MYMAP}" target="_blank" rel="noopener"><span aria-hidden="true">📌</span> {t("구글 지도","Google map")}</a>
</header>
<nav class="tabs" id="menu" aria-label="바로가기 Sections"><div>
  <a href="#summary">{t("한눈에","Overview")}</a><a href="#where">{t("위치","Map")}</a><a href="#prep">{t("출발 전 준비","Before you go")}</a><a href="#plan">{t("일정","Plan")}</a><a href="#resort">{t("리조트","Resort")}</a><a href="#eat">{t("꼭 먹을 것","Must-eats")}</a><a href="#ideas">{t("아이디어","Ideas")}</a><a href="#places">{t("갈 곳·식당","Places")}</a><a href="#shop">{t("쇼핑","Shopping")}</a><a href="#rate">{t("환율","Rates")}</a><a href="#tips">{t("현지 팁","Tips")}</a><a href="{MYMAP}" target="_blank" rel="noopener"><span aria-hidden="true">📌</span>&nbsp;{t("구글 지도","Google map")}</a>
</div></nav>

<a class="totop" href="#menu">{t("↑ 목차","↑ Menu")}</a>
<main>

<style>
.flight{{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;align-items:center;margin-top:10px}}
.flight .t{{font-size:1.6rem;font-weight:700;letter-spacing:-.02em;font-variant-numeric:tabular-nums;line-height:1.1}}
.flight .mid{{text-align:center;color:var(--muted);font-size:.82rem}}
.flight .mid::before{{content:"";display:block;width:48px;height:2px;background:var(--line);margin:0 auto 4px}}
.flight .r{{text-align:right}}
.head{{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}}
.kv{{display:flex;flex-direction:column;gap:10px;margin:12px 0 0}}
.kv dt{{color:var(--muted);font-size:.88rem;font-weight:600}}.kv dd{{margin:0}}
.note{{border-left:5px solid var(--open);background:var(--open-bg);border-radius:8px;padding:12px 14px}}
</style>
<h2 id="summary">{t("한눈에 보기","Overview")}</h2>
<div class="stack">
  <section class="card">
    <div class="head"><h3>{t("가는 편 · 대한항공 KE 467","Outbound · Korean Air KE 467")}</h3><span class="pill ok">{t("예약됨","Booked")}</span></div>
    <div class="flight">
      <div><div class="t">18:05</div><div>{t("인천 ICN","Incheon ICN")}</div><div class="muted">{t("12/23 수","Wed Dec 23")}</div></div>
      <div class="mid">{t("5시간 20분","5 h 20 min")}</div>
      <div class="r"><div class="t">21:25</div><div>{t("깜란 CXR","Cam Ranh CXR")}</div><div class="muted">{t("12/23 수 (현지 시각)","Wed Dec 23 (local time)")}</div></div>
    </div>
    <p class="muted" style="margin:10px 0 0;font-size:.9rem">{t("참고 · 기애·윤석네는 미국에서 아시아나 OZ 211로 와요 (12/21 월 23:00 미국 서부 출발 → 12/23 수 05:10 인천 도착). 인천에서 만나 KE 467을 함께 탑니다.","Note · Kiae and Yoonseok's family fly in from the US on Asiana OZ 211 (leaves the US West Coast Mon Dec 21 at 23:00, lands at Incheon Wed Dec 23 at 05:10). We all meet at Incheon and take KE 467 together.")}</p>
  </section>
  <section class="card">
    <div class="head"><h3>{t("오는 편 · 대한항공 KE 468","Return · Korean Air KE 468")}</h3><span class="pill ok">{t("예약됨","Booked")}</span></div>
    <div class="flight">
      <div><div class="t">23:05</div><div>{t("깜란 CXR","Cam Ranh CXR")}</div><div class="muted">{t("12/30 수 (현지 시각)","Wed Dec 30 (local time)")}</div></div>
      <div class="mid">{t("5시간","5 h")}</div>
      <div class="r"><div class="t">06:05</div><div>{t("인천 ICN","Incheon ICN")}</div><div class="muted">{t("12/31 목","Thu Dec 31")}</div></div>
    </div>
    <p class="muted" style="margin-top:8px">{t("베트남은 한국보다 2시간 느립니다.","Vietnam is 2 hours behind Korea.")}</p>
  </section>
  <section class="card">
    <div class="head"><h3>{t("공항 ↔ 리조트 차량","Airport ↔ resort ride")}</h3>{pill("ok")}</div>
    <dl class="kv">
      <div><dt>{t("도착하는 날","Arrival day")}</dt><dd>{t("12/23 수 밤, KE 467 도착에 맞춰 공항에서 대기","Wed Dec 23 at night, waiting at the airport for KE 467")}</dd></div>
      <div><dt>{t("차량","Vehicle")}</dt><dd>{t("리조트 전용 29인승 1대. 10명에 큰 짐이 10~12개라 16인승 밴에는 다 실리지 않아 큰 차로 잡았습니다.","One private 29-seat resort bus. With ten people and 10 to 12 large bags, a 16-seat van would not fit everything, so we booked the bigger one.")}</dd></div>
      <div><dt>{t("만나는 곳","Where to meet")}</dt><dd>{t("도착 터미널 <b>밖</b> 출구. Mia 리조트 팻말을 든 직원을 찾으세요.","<b>Outside</b> the arrivals terminal exit. Look for staff holding a Mia Resort sign.")}</dd></div>
      <div><dt>{t("소요","Ride time")}</dt><dd>{t("공항과 리조트 사이 차로 약 20분","About 20 minutes between the airport and the resort")}</dd></div>
      <div><dt>{t("돌아가는 날","Departure day")}</dt><dd>{t("12/30 수 20:00 리조트 출발. 차량은 예약해야 합니다.","Wed Dec 30, leaving the resort at 20:00. The ride still needs to be booked.")}</dd></div>
    </dl>
  </section>
  <section class="card">
    <div class="head"><h3>{t("숙소 · Mia Resort Nha Trang","Resort · Mia Resort Nha Trang")}</h3><span class="pill ok">{t("예약됨","Booked")}</span></div>
    <dl class="kv">
      <div><dt>{t("기간","Dates")}</dt><dd>{t("12/23 ~ 12/30 (5베드룸 레지던스)","Dec 23 to Dec 30 (Five-Bedroom Residence)")}</dd></div>
      <div><dt>{t("체크아웃","Check-out")}</dt><dd>{t("12/30 낮 12시. 이후 리조트에서 쉬실 분은 작은 원베드룸 빌라로 이동","12:00 noon on Dec 30. After that, anyone resting at the resort can move to the small one-bedroom villa")}</dd></div>
      <div><dt>{t("주소","Address")}</dt><dd>Bai Dong, Cam Lam, Khanh Hoa</dd></div>
      <div><dt>{t("리조트 전화","Resort phone")}</dt><dd>+84 258 3989 666<br>{t("핫라인 0941 800 888 (카카오톡 가능)","Hotline 0941 800 888 (KakaoTalk works too)")}</dd></div>
    </dl>
    <div class="two"><a class="btn" href="https://mianhatrang.com/" target="_blank" rel="noopener">{t("리조트 웹사이트","Resort website")}</a><a class="btn alt" href="{gmap("Mia Resort Nha Trang")}" target="_blank" rel="noopener">{t("지도 (구글맵)","Map (Google Maps)")}</a></div>
  </section>
  <section class="card">
    <div class="head"><h3>{t("조식 · 매일 07:00~10:00","Breakfast · daily 07:00 to 10:00")}</h3><span class="pill ok">{t("숙박에 포함","Included")}</span></div>
    <dl class="kv">
      <div><dt>{t("어디서","Where")}</dt><dd>{t("Kitchen by the Sea (수영장 옆 식당)","Kitchen by the Sea (the poolside restaurant)")}</dd></div>
      <div><dt>{t("무엇을","What")}</dt><dd>{t("제철 재료로 차린 뷔페. 베트남 음식과 서양 음식이 함께 나옵니다.","A fresh, seasonal buffet with both Vietnamese and Western dishes.")}</dd></div>
    </dl>
  </section>
</div>

<style>
.route{{list-style:none;margin:0;padding:0 0 0 26px;position:relative}}
.route::before{{content:"";position:absolute;left:7px;top:10px;bottom:10px;width:4px;background:var(--line);border-radius:2px}}
.route li{{position:relative;padding:0 0 6px}}
.route li.stop::before{{content:"";position:absolute;left:-26px;top:6px;width:18px;height:18px;border-radius:50%;background:var(--surface);border:4px solid var(--accent)}}
.route li.stop.us::before{{background:var(--accent)}}
.route li.leg{{color:var(--muted);font-size:.9rem;padding:4px 0 12px}}
.map{{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--line)}}
.map .sea{{fill:var(--plan-bg)}}.map .land{{fill:var(--ok-bg);stroke:var(--line);stroke-width:1}}
.map .leg{{fill:none;stroke:var(--accent);stroke-width:2.5;stroke-dasharray:2 7;stroke-linecap:round}}
.map .pin{{fill:var(--accent);stroke:var(--surface);stroke-width:2.5}}.map .pin.us{{fill:var(--open)}}
.map .ink{{fill:none;stroke:var(--ink);stroke-width:2}}
.map .lb{{font:600 13px var(--body);fill:var(--ink);paint-order:stroke;stroke:var(--surface);stroke-width:3.5px;stroke-linejoin:round}}
.map .lb.big{{font-size:15px;font-weight:600}}.map .lb.sub{{font-size:11.5px;font-weight:500;fill:var(--muted)}}
</style>
<h2 id="where">{t("위치 감 잡기","Where things are")}</h2>
<section class="card">
  <p class="muted" style="margin-bottom:12px">{t("숙소는 공항과 나트랑 시내 사이 해안도로에 있습니다. 시내와 공항이 서로 반대 방향입니다.","The resort is on the coast road between the airport and Nha Trang city. The city and the airport are in opposite directions.")}</p>
<svg class="map" viewBox="0 0 360 760" role="img" aria-label="나트랑 약도 Sketch map of the Nha Trang area">
<rect class="sea" width="360" height="760"/>
<polygon class="land" points="0,0 209.2,0.0 198.0,57.6 177.7,87.5 173.2,126.7 186.7,172.7 216.0,214.2 207.0,253.3 198.0,322.4 211.5,380.0 191.2,437.6 173.2,529.7 186.7,610.3 234.0,667.9 261.0,760.0 0,760"/>
<ellipse class="land" cx="319.5" cy="218.8" rx="38" ry="30"/>
<circle class="land" cx="276.7" cy="285.6" r="8"/>
<path class="leg" d="M162.0,131.3 L191.2,253.3 L207.0,380.0 L180.0,529.7 L222.7,695.5"/>
<circle class="pin" cx="128.3" cy="57.6" r="7"/><text class="lb ko" x="117.30000000000001" y="62.6" text-anchor="end">머드온천</text><text class="lb en" x="117.30000000000001" y="62.6" text-anchor="end">Mud baths</text>
<circle class="pin" cx="182.2" cy="73.7" r="7"/><text class="lb ko" x="194.2" y="78.7" text-anchor="start">포나가르 · 혼총곶</text><text class="lb en" x="194.2" y="78.7" text-anchor="start">Po Nagar · Hon Chong</text>
<circle class="pin" cx="162.0" cy="131.3" r="10"/><text class="lb big ko" x="177.0" y="133.3" text-anchor="start">나트랑 시내</text><text class="lb big en" x="177.0" y="133.3" text-anchor="start">Nha Trang city</text><text class="lb sub ko" x="177.0" y="150.3" text-anchor="start">대성당 · 야시장 · 롯데마트</text><text class="lb sub en" x="177.0" y="150.3" text-anchor="start">Cathedral · Night market</text><text class="lb sub ko" x="177.0" y="165.3" text-anchor="start">담시장 · 셔틀 타는 곳</text><text class="lb sub en" x="177.0" y="165.3" text-anchor="start">Lotte Mart · Shuttle stop</text>
<circle class="pin" cx="281.2" cy="186.5" r="7"/><text class="lb ko" x="283.2" y="210.5" text-anchor="middle">빈원더스</text><text class="lb en" x="283.2" y="210.5" text-anchor="middle">VinWonders</text>
<circle class="pin" cx="101.3" cy="253.3" r="7"/><text class="lb ko" x="112.3" y="258.3" text-anchor="start">100에그</text><text class="lb en" x="112.3" y="258.3" text-anchor="start">100 Egg</text>
<circle class="pin" cx="276.7" cy="285.6" r="7"/><text class="lb ko" x="288.7" y="290.6" text-anchor="start">혼땀섬</text><text class="lb en" x="288.7" y="290.6" text-anchor="start">Hon Tam</text>
<text class="lb sub ko" x="223.0" y="360" text-anchor="start">↑ 시내까지 차로 25~45분</text><text class="lb sub en" x="223.0" y="360" text-anchor="start">↑ City 25 to 45 min</text>
<circle class="pin us" cx="207.0" cy="380.0" r="11"/><text class="lb big ko" x="223.0" y="381.0" text-anchor="start">Mia Resort</text><text class="lb big en" x="223.0" y="381.0" text-anchor="start">Mia Resort</text><text class="lb sub ko" x="223.0" y="398.0" text-anchor="start">우리 숙소</text><text class="lb sub en" x="223.0" y="398.0" text-anchor="start">Where we stay</text>
<circle class="pin" cx="171.0" cy="529.7" r="7"/><text class="lb ko" x="183.0" y="534.7" text-anchor="start">바이다이 해변</text><text class="lb en" x="183.0" y="534.7" text-anchor="start">Bai Dai Beach</text>
<text class="lb sub ko" x="223.0" y="416" text-anchor="start">↓ 공항까지 차로 15~25분</text><text class="lb sub en" x="223.0" y="416" text-anchor="start">↓ Airport 15 to 25 min</text>
<circle class="pin" cx="222.7" cy="695.5" r="9"/><text class="lb big ko" x="208.7" y="700.5" text-anchor="end">깜란 공항 (CXR)</text><text class="lb big en" x="208.7" y="700.5" text-anchor="end">Cam Ranh Airport (CXR)</text>
<path class="ink" d="M24,44 L24,18 M17,27 L24,16 L31,27"/><text class="lb sub ko" x="24" y="60" text-anchor="middle">북</text><text class="lb sub en" x="24" y="60" text-anchor="middle">N</text>
<path class="ink" d="M20,738 h103.6 M20,732 v12 M123.6,732 v12"/><text class="lb sub ko" x="72" y="726" text-anchor="middle">5 km</text><text class="lb sub en" x="72" y="726" text-anchor="middle">5 km</text>
</svg>
  <p class="muted" style="margin-top:8px">{t("손으로 그린 약도입니다. 해안선은 단순하게 그렸습니다.","A hand-drawn sketch map. The coastline is simplified.")}</p>
  <p style="margin-top:12px"><a class="btn" href="https://www.google.com/maps/dir/?api=1&origin=Cam+Ranh+International+Airport&destination=Nha+Trang+Cathedral&waypoints=Mia+Resort+Nha+Trang" target="_blank" rel="noopener">{t("구글맵에서 실제 지도 보기","See the real map in Google Maps")}</a></p>
  <p style="margin-top:10px"><a class="btn" href="{MYMAP}" target="_blank" rel="noopener">📍 {t("갈 곳·식당 전체 지도 (구글 지도)","All our places on one map (Google My Maps)")}</a></p>
</section>

<style>
.check{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}}
.check li{{border-top:1px solid var(--line)}}.check li:first-child{{border-top:0}}
.check label{{display:grid;grid-template-columns:34px 1fr;gap:10px;padding:14px 0;cursor:pointer;align-items:start}}
.check input{{width:30px;height:30px;margin:2px 0 0;accent-color:var(--accent)}}
.check b{{display:block}}
.check input:checked+span b{{text-decoration:line-through;color:var(--muted)}}
.check .btn{{display:flex;width:100%;margin-top:12px}}
</style>
<h2 id="prep">{t("출발 전 준비","Before you go")}</h2>
<section class="card"><ul class="check">
  <li><label for="ck-apps"><input type="checkbox" id="ck-apps"><span><b>{t("1. 택시 앱 두 개 설치","1. Install two taxi apps")}</b>{t("<b style='display:inline'>Grab</b>(그랩)과 <b style='display:inline'>Green SM</b>(현지 이름 Xanh SM, 하늘색 전기택시). 두 앱 모두 타기 전에 요금이 보입니다. 가입할 때 문자 인증이 필요하니 꼭 출국 전에, 지금 쓰는 번호로 가입하고 카드까지 등록하세요. Grab에서 지역을 고르라고 하면 <b style='display:inline'>Khanh Hoa</b>(칸호아)를 고르면 돼요. 나트랑이 칸호아 성에 속해 있어서 그렇게 나와요.","<b style='display:inline'>Grab</b> and <b style='display:inline'>Green SM</b> (called Xanh SM locally, the teal electric taxis). Both show the fare before you ride. Sign-up needs a text-message code, so sign up before leaving, with your current number, and add a card. If Grab asks you to choose a region, pick <b style='display:inline'>Khanh Hoa</b>. Nha Trang is in Khanh Hoa province, so that is how Grab lists it.")}</span></label></li>
  <li><label for="ck-map"><input type="checkbox" id="ck-map"><span><b>{t("2. 구글맵 설치","2. Install Google Maps")}</b>{t("네이버지도와 카카오맵은 베트남에서 거의 쓸 수 없습니다.","Naver Map and KakaoMap barely work in Vietnam.")}</span></label></li>
  <li><label for="ck-data"><input type="checkbox" id="ck-data"><span><b>{t("3. eSIM 또는 로밍","3. eSIM or roaming")}</b>{t("eSIM은 내 휴대폰이 지원하는 기종인지 먼저 확인하세요. 통신사 잠금(약정)이 걸린 미국 휴대폰은 다른 회사 eSIM을 못 쓸 수 있습니다. 잘 모르겠으면 통신사 로밍이 가장 간단합니다.","For an eSIM, first check that your phone supports it. US phones locked to a carrier may not accept another company's eSIM. If unsure, your carrier's roaming plan is the simplest choice.")}</span></label></li>
  <li><label for="ck-cash"><input type="checkbox" id="ck-cash"><span><b>{t("4. 현금 준비","4. Bring cash")}</b>{t("시장, 길거리 음식, 작은 식당, 팁은 현금입니다. 리조트, 큰 마트, 큰 식당은 카드가 되지만 현지 식당은 카드 수수료 3%를 붙이는 곳이 많습니다. 현지 ATM에서 뽑을 때 달러로 환산해 주겠다는 안내가 나오면 거절하고 동(VND)으로 뽑으세요.<br><b style='display:inline'>한국 신용카드로 ATM 인출</b> · Visa나 Mastercard 로고가 있으면 베트남 ATM에서 동을 뽑을 수 있습니다. 카드 비밀번호 4자리를 넣고, 6자리를 물으면 뒤에 00을 붙입니다. 신용카드 현금서비스라 인출 수수료, 해외 이용 수수료, 현지 ATM 수수료가 붙습니다.<br><b style='display:inline'>QR 결제 앱 퍼플 GLN</b> · 한국 은행 계좌가 있으면 쓸 수 있습니다. 계좌를 연결해 두면 VietQR, VNPAY, MoMo, ZaloPay 로고가 있는 가게에서 QR을 찍어 동으로 결제합니다. 수수료가 현지 식당의 카드 수수료보다 쌉니다. 본인 인증에 한국 휴대폰 문자가 필요하니 <b style='display:inline'>출발 전에 한국에서</b> 설치하고 등록하세요. 토스, 하나머니, KB스타뱅킹 앱의 해외 결제 메뉴로도 같은 서비스를 씁니다. 개인 계좌 송금용 QR은 안 될 수 있으니 소액 현금도 챙기세요. 결제 전 원화 금액을 보고 0 개수를 한 번 더 확인하세요.","Markets, street food, small restaurants and tips are cash only. The resort, big marts and larger restaurants take cards, though local restaurants often add a 3% card fee. At an ATM, if it offers to convert to dollars, decline and withdraw in dong (VND).<br><b style='display:inline'>ATM with a Korean credit card</b> · Cards with a Visa or Mastercard logo can withdraw dong at Vietnamese ATMs. Enter your 4-digit card PIN; if it asks for 6 digits, add 00 at the end. It counts as a credit card cash advance, so there is a withdrawal fee, an overseas fee and a local ATM fee.<br><b style='display:inline'>Purple GLN QR payment app</b> · For anyone with a Korean bank account. Link the account and pay in dong by scanning the QR code at shops showing VietQR, VNPAY, MoMo or ZaloPay. Fees are lower than the card fee local restaurants add. Verification needs a text to your Korean phone, so install and register it <b style='display:inline'>in Korea before you leave</b>. The overseas payment menus in Toss, Hana Money and KB Star Banking use the same service. Personal bank-transfer QR codes may not work, so keep a little cash. Before paying, check the won amount to make sure the number of zeros is right.")}</span></label></li>
  <li><label for="ck-visa"><input type="checkbox" id="ck-visa"><span><b>{t("5. 여권과 비자 확인","5. Check passport and visa")}</b>{t("모든 여권은 유효기간이 6개월 이상 남아 있어야 합니다.<br><b style='display:inline'>한국 여권</b> · 45일 무비자. 따로 할 일이 없습니다.<br><b style='display:inline'>싱가포르 여권</b> · 30일 무비자. 따로 할 일이 없습니다.<br><b style='display:inline'>미국 여권</b> · 전자비자(e-visa)를 미리 받아야 합니다. 공식 사이트 evisa.gov.vn 에서 단수 25달러, 처리에 3~5일 걸리니 늦어도 12월 15일까지 신청하세요.","Every passport needs at least 6 months of validity left.<br><b style='display:inline'>Korean passport</b> · 45 days visa-free. Nothing to do.<br><b style='display:inline'>Singapore passport</b> · 30 days visa-free. Nothing to do.<br><b style='display:inline'>US passport</b> · An e-visa is required in advance: single entry, 25 US dollars on the official site evisa.gov.vn. It takes 3 to 5 days, so apply by December 15 at the latest.")}</span></label></li>
  <li><label for="ck-pai"><input type="checkbox" id="ck-pai"><span><b>{t("6. 온라인 사전 입국신고 (PAI)","6. Online pre-arrival form (PAI)")}</b>{t("깜란 공항은 2026년 6월부터 외국인 입국자에게 온라인 사전 입국신고를 받습니다. 무료이고, <b style='display:inline'>도착 72시간 전부터</b> 작성할 수 있으니 12월 20일 밤 이후에 하세요. 아이 포함 한 사람씩 작성하고, 받은 QR코드는 캡처해서 입국심사 때 여권과 함께 보여 줍니다. 공식 사이트만 쓰세요. 돈을 받는 대행 사이트는 피하세요.","Since June 2026, Cam Ranh airport asks foreign arrivals to file an online pre-arrival form. It is free and opens <b style='display:inline'>72 hours before arrival</b>, so do it after the night of December 20. Each person needs one, children included. Screenshot the QR code and show it with your passport at immigration. Use only the official site and avoid agencies that charge a fee.")}<a class="btn" href="https://prearrival.immigration.gov.vn/" target="_blank" rel="noopener">{t("공식 신고 사이트 열기","Open the official form")}</a></span></label></li>
  <li><label for="ck-pack"><input type="checkbox" id="ck-pack"><span><b>{t("7. 짐 챙기기","7. Packing")}</b>{t("아쿠아슈즈, 어두운 색 수영복(머드온천 얼룩), 선크림, 모자, 얇은 겉옷, 접이식 우산, 모기 기피제.<br><b style='display:inline'>가족 티셔츠</b> · 하와이에서 입었던 엄마·아빠 티셔츠를 가져가요. 벽에 걸 팔순 기념 글(천)은 소정 언니가 어머님 용으로 준비하고 있어요.","Water shoes, a dark swimsuit (mud baths stain), sunscreen, a hat, a light layer, a folding umbrella and mosquito repellent.<br><b style='display:inline'>Family T-shirts</b> · Bring the Mom and Dad T-shirts from Hawaii. Sojung is preparing the cloth banner for Mom's 80th that hung on the wall.")}</span></label></li>
</ul></section>

<style>
.day{{display:grid;grid-template-columns:62px 1fr;gap:12px;padding:16px 0;border-top:1px solid var(--line)}}
.day:first-child{{border-top:0;padding-top:0}}.day:last-child{{padding-bottom:0}}
.day .d{{font-weight:600;font-variant-numeric:tabular-nums;line-height:1.2;font-size:1.1rem}}
.day .d small{{display:block;font-weight:500;color:var(--muted);font-size:.88rem}}
.day ul{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px}}
.day li{{display:flex;flex-direction:column;gap:3px;align-items:flex-start}}
.legend{{display:flex;flex-wrap:wrap;gap:6px 10px;margin-bottom:12px;align-items:center}}
</style>
<h2 id="plan">{t("날짜별 일정","Day-by-day plan")}</h2>
<div class="legend">{pill("ok")}{pill("plan")}{pill("idea")}{pill("open")}{pill("free")}</div>
<p class="muted" style="margin-bottom:12px">{t("'자유'인 날은 정해진 일정이 없습니다. 밑줄 친 글자를 누르면 설명으로 이동합니다.","Free days have nothing fixed. Tap any underlined word to jump to its details.")}</p>
<section class="card">{"".join(days)}</section>
<section class="card" id="mudspa" style="margin-top:12px"><h3><span aria-hidden="true">♨️</span> {t("29일 머드스파 준비물","What to bring to the mud spa (Dec 29)")}</h3>
  {ul([("<b>어두운색 수영복</b>: 머드가 묻으면 잘 안 빨린다고 해요. 버려도 아깝지 않은 것이 좋아요.","<b>A dark swimsuit</b>: mud is said to be hard to wash out, so bring one you won't mind throwing away."),
       ("<b>남자분들은 상의도</b>: 여자는 민소매와 반바지를, 남자는 바지만 준다고 해요. 어두운색에 버려도 아깝지 않은 상의를 챙기시면 좋아요.","<b>Men, a top too</b>: women are said to get a sleeveless top and shorts, men only shorts. A dark top you won't mind throwing away is a good idea."),
       ("<b>비닐봉지</b>: 젖은 수영복 담을 것.","<b>A plastic bag</b> for the wet swimsuit."),
       ("<b>수건</b>: 주기는 하는데 모자랄 수 있어요. 필요하신 분은 빌라에 있는 수영장 수건을 챙겨 주세요.","<b>A towel</b>: they provide some, but maybe not enough. If you need one, bring a pool towel from the villa."),
       ("<b>샤워용품</b>: 없을 수도 있으니 씻을 것을 챙기시면 좋아요.","<b>Toiletries</b>: there may be none there, so bring your own.")])}
  <p class="muted" style="margin-top:10px">{t("샤워 시설이 좋지는 않다고 해요. 거기서는 간단히 씻고, 숙소에 와서 제대로 씻는다고 생각하시면 편해요.","The showers are said to be basic. Plan on a quick rinse there and a proper shower back at the resort.")}</p>
</section>

<style>
.idea h3{{margin-bottom:4px}}
.idea .meta{{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}}
.chip{{font-size:.82rem;font-weight:600;padding:3px 10px;border-radius:999px;background:var(--accent-soft);color:var(--accent)}}
</style>
<h2 id="resort">{t("리조트 안에서","At the resort")}</h2>
<div class="stack">
  <p class="note">{t("<b>계단 주의</b><br>리조트 전체가 언덕 지형이고 엘리베이터가 없습니다. 전기 버기(카트)를 24시간 부를 수 있으니 이용하면 좋습니다. 해변 물가에는 자갈이 있어 아쿠아슈즈가 있으면 좋습니다.","<b>Mind the steps</b><br>The whole resort is on a hillside and has no elevators. Electric buggies can be called 24 hours a day, so feel free to use them. The beach entry is pebbly, so water shoes help.")}</p>
  <section class="card"><h3>{t("우리 빌라","Our villa")}</h3>
  {ul([("3층 구조, 침실 5개, 10인 식탁, 놀이방, 테라스.","Three floors, five bedrooms, a dining table for ten, an entertainment room and a terrace."),
       ("전용 인피니티 풀 (깊이 1.4m). 아이들은 어른과 함께.","Private infinity pool (1.4 m deep). Children swim with an adult."),
       ("주방은 냉장고와 전자레인지만 있는 간이 주방이라 요리는 어렵습니다.","The kitchen is basic, with a fridge and microwave only, so real cooking isn't possible.")])}
  </section>
  <section class="card"><h3>{t("조식","Breakfast")}</h3>
  {ul([("<b>조식은 숙박에 포함되어 있습니다.</b> 따로 돈을 내지 않습니다.","<b>Breakfast is included in our stay.</b> There is nothing extra to pay."),
       ("<b>Kitchen by the Sea</b> 뷔페, 매일 07:00~10:00.","Buffet at <b>Kitchen by the Sea</b>, daily 07:00 to 10:00."),
       ("쌀국수를 즉석에서 말아 주고, 반미와 에그 베네딕트 등 베트남식과 서양식이 함께 나옵니다. 후기 평이 아주 좋습니다.","Pho made to order, plus banh mi, eggs Benedict and other Vietnamese and Western dishes. Reviews are excellent.")])}
  </section>
  <section class="card" id="r-food"><h3>{t("식당과 바","Restaurants and bar")}</h3>
  {ul([("<b>Kitchen by the Sea</b> · 07:00~22:00. 베트남 음식과 인터내셔널. 토요일 저녁에는 해산물·고기 뷔페.","<b>Kitchen by the Sea</b> · 07:00 to 22:00. Vietnamese and international. Seafood and meat buffet on Saturday evenings."),
       ("<b>La Baia</b> <span class=\"pill ok\">👌 향신료 적어요</span> · 이탈리안 해산물, 저녁 중심. 랍스터·새우·홍합·굴이 나오는 오션 플래터가 대표 메뉴.","<b>La Baia</b> <span class=\"pill ok\">👌 Light on herbs</span> · Italian seafood, mainly dinner. The ocean platter with lobster, shrimp, mussels and oysters is the signature."),
       ("<b>Mojito's</b> · 11:00~21:30. 타파스와 칵테일.","<b>Mojito's</b> · 11:00 to 21:30. Tapas and cocktails."),
       ("<b>가격대</b> · 메인 요리 25만~60만 동, 스테이크 115만 동 안팎. 봉사료와 세금 약 15.5%가 따로 붙습니다.","<b>Prices</b> · Mains 250,000 to 600,000 dong, steak around 1,150,000 dong. About 15.5% service charge and tax is added.")])}
  <div class="stackbtns">
    <a class="btn" href="https://mianhatrang.com/wine-dine/kitchen-by-the-sea/" target="_blank" rel="noopener">{t("Kitchen by the Sea 메뉴 보기","Kitchen by the Sea: see the menu")}</a>
    <a class="btn" href="https://mianhatrang.com/wine-dine/la-baia-italian-restaurant/" target="_blank" rel="noopener">{t("La Baia 메뉴 보기","La Baia: see the menu")}</a>
    <a class="btn alt" href="https://mianhatrang.com/wine-dine/mojitos-lounge-bar/" target="_blank" rel="noopener">{t("Mojito's 메뉴 보기","Mojito's: see the menu")}</a>
  </div>
  </section>
  <section class="card" id="r-room"><h3>{t("룸서비스","Room service")}</h3>
  {ul([("11:00~21:30. 한국어 메뉴가 있습니다.","11:00 to 21:30. A Korean menu is available."),
       ("<b>패밀리 세트 125만 동</b> · 베트남식 또는 서양식 6가지와 과일. 빌라에서 다 같이 먹기 좋습니다.","<b>Family set, 1,250,000 dong</b> · Six Vietnamese or Western dishes plus fruit. Good for eating together at the villa."),
       ("쌀국수 21.5만~28.5만 동, 반미 16.5만 동, 해산물 볶음밥 36.5만 동, 피자 34.5만~42.5만 동, 키즈 메뉴 14.5만~25.5만 동.","Pho 215,000 to 285,000 dong, banh mi 165,000, seafood fried rice 365,000, pizza 345,000 to 425,000, kids menu 145,000 to 255,000.")])}
  </section>
  <section class="card" id="r-todo"><h3>{t("즐길 거리","Things to do")}</h3>
  {ul([("인피니티 풀 2곳과 키즈풀, 전용 해변, 리조트 앞 스노클링, 카약과 패들보드.","Two infinity pools and a kids pool, a private beach, snorkeling off the beach, kayaks and paddleboards."),
       ("<b>쿠킹클래스</b> · 매일 11:30~13:00, 1인 59만 동부터. 하루 전 예약.","<b>Cooking class</b> · Daily 11:30 to 13:00, from 590,000 dong per person. Book a day ahead."),
       ("<b>해변 요가 (무료)</b> · 수·금 16:30, 일 06:00. 하루 전 예약.","<b>Beach yoga (free)</b> · Wed and Fri 16:30, Sun 06:00. Book a day ahead."),
       ("<b>키즈클럽</b> · 만들기, 베이킹 클래스.","<b>Kids club</b> · Crafts and baking classes."),
       ("<b>Ô Spa</b> · 08:30~22:00. 아이들용 틴 스파도 있습니다. 여럿이 가려면 미리 예약하세요.","<b>Ô Spa</b> · 08:30 to 22:00. There is a teen spa for kids too. Book ahead for a group."),
       ("테니스, 농구, 헬스장.","Tennis, basketball and a gym.")])}
  <p style="margin-top:14px"><a class="btn" href="https://mianhatrang.com/activities/" target="_blank" rel="noopener">{t("리조트 액티비티 보기","See resort activities")}</a></p>
  </section>
  <section class="card"><h3>{t("무료 시내 셔틀","Free city shuttle")}</h3>
  <dl class="kv">
    <div><dt>{t("리조트 출발","Leaves the resort")}</dt><dd><b>10:00 · 15:00 · 20:30</b></dd></div>
    <div><dt>{t("시내 출발 (돌아오는 차)","Leaves the city (return)")}</dt><dd><b>10:30 · 15:30 · 21:00</b><br>{t("타는 곳: Quinter Central 호텔 앞, 86/4 Tran Phu","Stop: in front of Quinter Central hotel, 86/4 Tran Phu")}</dd></div>
  </dl>
  {ul([("마지막 차가 21:00이라 늦은 저녁을 먹으면 Grab이나 택시로 돌아와야 합니다.","The last bus is at 21:00, so after a late dinner you need a Grab or taxi back."),
       ("리조트 주변에는 걸어서 갈 수 있는 가게나 식당이 없습니다.","There are no shops or restaurants within walking distance of the resort.")])}
  <p style="margin-top:14px"><a class="btn" href="{gmap("Quinter Central Nha Trang")}" target="_blank" rel="noopener">{t("셔틀 타는 곳 지도","Map of the shuttle stop")}</a></p>
  </section>
</div>

<style>
.eats{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}}
.eats li{{padding:14px 0;border-top:1px solid var(--line)}}.eats li:first-child{{border-top:0;padding-top:0}}.eats li:last-child{{padding-bottom:0}}
.eats .vn{{color:var(--muted);font-size:.88rem;font-weight:500;margin-left:6px}}
.go{{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:8px}}
.golab{{font-size:.8rem;color:var(--muted);width:100%}}
.go a{{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;background:var(--accent-soft);color:var(--accent);font-weight:600;font-size:.9rem;text-decoration:none}}
.gosub{{font-size:.85rem;font-weight:600;margin:12px 0 0!important}}
.gosub+.go .golab{{display:none}}
.menu{{background:var(--accent-soft);border-radius:10px;padding:10px 12px;margin-top:10px!important}}
</style>
<h2 id="eat">{t("꼭 먹어볼 것","Must-eats")}</h2>
<p class="muted" style="margin-bottom:10px">{t("메뉴 이름이 낯설면 베트남어 이름을 직원에게 보여 주세요.","If a dish name is unfamiliar, show the Vietnamese name to the staff.")}</p>
<div class="stack">
  <section class="card spicebox" id="spice"><h3>{t("향신료가 걱정되면","Worried about herbs and spice?")}</h3>
  <p class="muted" style="margin-top:4px">{t("이 페이지의 식당 카드에 아래 표시를 붙여 두었어요. 식당에 실제로 있는 표시는 아니에요.","We added these tags to the restaurant cards on this page. You won't see them at the restaurants.")}</p>
  <ul class="spleg">
    <li><span class="sp mild">{t("👌 향신료 적어요","👌 Light on herbs")}</span><br>{t("고수 같은 향신료 걱정이 거의 없는 곳","Little cilantro or strong herbs to worry about")}</li>
    <li><span class="sp ask">{t("✋ 고수 빼면 OK","✋ OK without cilantro")}</span><br>{t("주문할 때 한마디면 되는 곳","Just say so when ordering")}</li>
    <li><span class="sp herb">{t("🌿 허브 듬뿍","🌿 Lots of herbs")}</span><br>{t("고수·민트를 싸 먹는 게 핵심. 고기만 먹어도 돼요","Wrapping with cilantro and mint is the point; the meat alone is fine too")}</li>
  </ul>
  <div class="say">
    <p><span><b lang="vi">Không rau mùi</b>{t("콤 자우 무이 · 고수 빼 주세요","\"kohm zow moo-ee\" · No cilantro, please")}</span></p>
    <p><span><b lang="vi">Không cay</b>{t("콤 까이 · 맵지 않게 해 주세요","\"kohm kai\" · Not spicy, please")}</span></p>
  </div>
  <p class="muted" style="margin-top:10px">{t("이 화면을 직원에게 보여 줘도 됩니다.","You can also just show this screen to the staff.")}</p>
  </section>
  <section class="card"><h3>{t("해산물","Seafood")}</h3>
  <ul class="list">
    <li>{t("<b>랍스터·크레이피시</b> · 버터갈릭 구이나 치즈 구이가 인기입니다. 랍스터와 게를 넣으면 1인 30만~80만 동.","<b>Lobster and crayfish</b> · Butter garlic or cheese-grilled are the favorites. With lobster and crab, budget 300,000 to 800,000 dong per person.")}</li>
    <li>{t("<b>맛조개 모닝글로리 볶음</b>, 새우 구이, 조개찜, 해물라면.","<b>Razor clams with morning glory</b>, grilled shrimp, steamed clams, seafood ramen.")}</li>
    <li>{t("🌶️ <b>매울 수 있는 것</b> · 새콤한 해물 핫팟(라우)과 고추가 들어간 볶음. 숯불구이·버터갈릭·치즈 구이는 향신료 없이 먹을 수 있어요.","🌶️ <b>Can be spicy</b> · The tangy seafood hot pot (lau) and stir-fries with chili. Charcoal-grilled, butter garlic and cheese-grilled dishes have no strong spice.")}</li>
    <li>{t("<b>주문 요령</b> · 수조에서 꺼내기 전에 kg당 가격을 확정하세요. 가격이 100g 기준인지 1kg 기준인지도 확인합니다.","<b>How to order</b> · Agree the price per kilogram before anything leaves the tank, and check whether the listed price is per 100 g or per 1 kg.")}</li>
  </ul>
  <p class="gosub">{t("숙소 근처","Near the resort")}</p>{go(("p-mong-uoc","몽억","Mong Uoc"),("p-xom-bien","쏨비엔","Xom Bien"),("p-thao-thien","타오티엔","Thao Thien"))}
  <p class="gosub">{t("시내","City")}</p>{go(("p-vinh-xanh-seafood","빈산","Vinh Xanh"),("p-moc-seafood","목","Moc"),("p-thanh-suong","타잉스엉","Thanh Suong"),("p-lala-seafood","라라","Lala"),("p-jj-seafood","JJ","JJ"),("p-dong-hai-seafood","동하이","Dong Hai"))}
  </section>
  <section class="card"><h3>{t("국수와 현지 음식","Noodles and local dishes")}</h3>
  <ul class="eats">
    <li><b>{t("쌀국수","Pho")}</b><span class="vn" lang="vi">Phở</span><br>{t("맑은 소고기 국물의 국수. 나트랑에서는 펄펄 끓는 뚝배기에 나오는 쌀국수가 유명합니다. 한 그릇 5만~8.5만 동.","Beef noodle soup in a clear broth. In Nha Trang, pho served boiling in a clay pot is the famous version. 50,000 to 85,000 dong a bowl.")}{go(("p-pho-hanh-phuc-clay-pot-pho","포한푹","Pho Hanh Phuc"))}</li>
    <li><b>{t("어묵 국수 (분짜까)","Fish-cake noodles (bun cha ca)")}</b><span class="vn" lang="vi">Bún chả cá</span><br>{t("생선·오징어 어묵을 올린 맑은 국수. 국물이 담백해 아침으로 좋습니다. 3.5만~6.5만 동.","Noodle soup with fish or squid cakes in a light, clear broth. Good for breakfast. 35,000 to 65,000 dong.")}{go(("p-hai-ca","하이까","Hai Ca"),("p-bun-ca-nguyen-loan","응우옌로안","Nguyen Loan"))}</li>
    <li><b>{t("넴느엉","Nem nuong")}</b><span class="vn" lang="vi">Nem nướng</span><br>{t("숯불에 구운 돼지고기를 채소와 함께 라이스페이퍼에 싸 먹습니다. 나트랑 대표 음식. 세트 5만~13만 동.","Charcoal-grilled pork rolled in rice paper with herbs. Nha Trang's signature dish. Sets are 50,000 to 130,000 dong.")}{go(("p-nem-nuong-dang-van-quyen","당반꾸옌","Dang Van Quyen"))}</li>
    <li><b>{t("반쎄오","Banh xeo")}</b><span class="vn" lang="vi">Bánh xèo</span><br>{t("바삭하게 부친 베트남식 부침개. 나트랑은 오징어와 새우를 넣습니다.","A crispy Vietnamese pancake. In Nha Trang it comes with squid and shrimp.")}{go(("p-madam-phuong","마담프엉","Madam Phuong"),("p-em-oi-cam-ranh","엠어이 (숙소 근처)","Em Oi (near the resort)"))}</li>
    <li><b>{t("베트남 가정식","Vietnamese home cooking")}</b><span class="vn" lang="vi">Cơm nhà</span><br>{t("밥에 반찬과 국을 곁들이는 집밥 스타일. 여럿이 나눠 먹기 좋습니다.","Rice with shared dishes and soup, home style. Good for a group.")}{go(("p-chuon-chuon-kim","촌촌킴","Chuon Chuon Kim"),("p-ot-hiem","엇히엠","Ot Hiem"),("p-den-long-do","덴롱도","Den Long Do"))}</li>
    <li><b>{t("반미","Banh mi")}</b><span class="vn" lang="vi">Bánh mì</span><br>{t("바게트 샌드위치. 고수를 못 먹으면 &quot;không rau mùi(콤 자우 무이)&quot;라고 말하세요.","Baguette sandwich. If you don't eat cilantro, say &quot;không rau mùi&quot;.")}{go(("p-banh-mi-phan","반미판","Banh Mi Phan"),("p-banh-mi-viet","반미비엣","Banh Mi Viet"))}</li>
    <li><b>{t("반깐","Banh can")}</b><span class="vn" lang="vi">Bánh căn</span><br>{t("숯불 화덕에서 굽는 작은 쌀가루 팬케이크. 메추리알이나 해산물을 올립니다. 오후에만 팔고 2.5만~4.3만 동.","Small rice-flour pancakes cooked over charcoal, topped with quail egg or seafood. Sold in the afternoon only, 25,000 to 43,000 dong.")}</li>
    <li><b>{t("보네","Bo ne")}</b><span class="vn" lang="vi">Bò né</span><br>{t("철판 소고기와 달걀. 반미 빵을 찍어 먹는 아침 메뉴.","Sizzling beef and egg on a hot plate, eaten with bread. A breakfast dish.")}</li>
  </ul></section>
  <section class="card"><h3>{t("음료와 디저트","Drinks and desserts")}</h3>
  <ul class="eats">
    <li><b>{t("코코넛 커피","Coconut coffee")}</b><span class="vn" lang="vi">Cà phê cốt dừa</span><br>{t("코코넛 슬러시에 진한 커피를 부은 음료.","Strong coffee over coconut slush.")}{go(("p-cong-caphe","콩카페","Cong Caphe"),("p-cccp-coffee","CCCP 커피","CCCP Coffee"),("p-p2-cafe","P2 카페","P2 Cafe"),("p-ola-cafe","올라 카페","Ola Cafe"),("p-capybara-cafe","카피바라 카페","Capybara Cafe"))}</li>
    <li><b>{t("연유 커피","Iced milk coffee")}</b><span class="vn" lang="vi">Cà phê sữa đá</span><br>{t("연유를 넣은 진한 아이스 커피. 꽤 달고 진합니다.","Strong iced coffee with condensed milk. Sweet and strong.")}</li>
    <li><b>{t("망고 빙수·망고 스무디","Mango shaved ice and smoothies")}</b><span class="vn" lang="vi">Sinh tố xoài</span><br>{t("냉동이 아닌 생망고를 올린 빙수가 인기입니다.","Shaved ice topped with fresh, not frozen, mango is the favorite.")}{go(("p-the-bing-bing-mango-bingsu","더빙빙","The Bing Bing"))}</li>
    <li><b>{t("고구마 튀김","Sweet potato fries")}</b><span class="vn" lang="vi">Khoai lang lắc</span><br>{t("가늘게 튀긴 고구마에 치즈 가루를 흔들어 묻힌 길거리 간식.","Thin sweet potato fries shaken with cheese powder. A street snack.")}{go(("p-chuc-chip-sweet-potato-fries","척칩","Chuc Chip"))}</li>
    <li><b>{t("열대과일","Tropical fruit")}</b><br>{t("망고, 용과, 패션프루트. 마트나 시장에서 사서 숙소에서 드세요.","Mango, dragon fruit, passion fruit. Buy at a mart or market and eat at the villa.")}{go(("p-mymy-fruit-cut-fruit","미미프루츠 (손질 과일)","MYMY Fruit (cut)"),("p-65b-fruit-shop-the-original","65B 과일가게","65B Fruit Shop"),("p-xom-moi-market","쏨모이 시장","Xom Moi Market"),("p-lotte-mart-gold-coast-mall","롯데마트","Lotte Mart"),("p-dam-market","담시장","Dam Market"))}</li>
  </ul></section>
  <section class="card"><h3>{t("맥주","Beer")}</h3>
  <p class="muted" style="margin-top:6px">{t("마트에서 캔 하나에 1만 5천 동부터. 식당에서는 얼음을 넣어 마시기도 합니다.","From about 15,000 dong a can at a mart. Restaurants often serve it over ice.")}</p>
  <ul class="eats">
    <li><b>{t("사이공 (Bia Saigon)","Bia Saigon")}</b><br>{t("남부를 대표하는 맥주. 초록 라벨의 사이공 스페셜이 가장 무난하고 깔끔합니다.","The beer of the south. Saigon Special, with the green label, is the clean, easy pick.")}</li>
    <li><b>{t("333 (바바바)","333 (Ba Ba Ba)")}</b><br>{t("현지인이 즐겨 마시는 맥주. 쓴맛이 조금 강하고 가장 쌉니다.","A local favorite. A little more bitter than the others, and the cheapest.")}</li>
    <li><b>{t("타이거 (Tiger)","Tiger")}</b><br>{t("싱가포르 맥주지만 베트남 어디에나 있습니다. 은색 캔의 타이거 크리스탈이 가볍습니다.","A Singapore beer sold everywhere in Vietnam. Tiger Crystal, in the silver can, is the lighter one.")}</li>
    <li><b>{t("라루 (Larue)","Larue")}</b><br>{t("호랑이 그림의 베트남 중부 맥주. 베트남 최초의 상업 맥주입니다.","A central Vietnam beer with a tiger on the label, and the country's first commercial beer.")}</li>
    <li><b>{t("수제 맥주","Craft beer")}</b><br>{t("시내 해변의 루이지애나 브루하우스는 직접 만든 맥주와 피자, 해산물을 파는 곳입니다.","Louisiane Brewhouse on the city beach brews its own beer and serves pizza and seafood.")}</li>
  </ul></section>
</div>
<p class="michelin" id="michelin">{t("* 미슐랭 별은 어디에? 미슐랭 가이드 베트남(2026년판)은 하노이, 호치민, 다낭 세 도시만 다룹니다. 나트랑은 아직 미슐랭 도시가 아니어서 별도, 빕구르망도 없어요. 그래서 이 페이지의 기준은 '현지인이 줄 서는 집'입니다. 한 가지 메뉴로 승부하는 넴느엉 당반꾸옌, 분짜까 응우옌로안, 뚝배기 쌀국수 포한푹을 '우리 가족 빕구르망'으로 골랐어요.","* Where are the Michelin stars? The Michelin Guide Vietnam (2026) covers only Hanoi, Ho Chi Minh City and Da Nang. Nha Trang is not a Michelin city yet, so no stars and no Bib Gourmand. Our rule here is simple: where the locals queue. Three one-dish specialists, Nem Nuong Dang Van Quyen, Bun Ca Nguyen Loan and clay-pot pho at Pho Hanh Phuc, are our family's own Bib Gourmand.")}</p>

<style>
.fbox{{background:var(--surface);border-radius:16px;padding:12px 12px 4px;margin-bottom:12px}}
.flab{{font-size:.82rem;font-weight:600;color:var(--muted);margin:0 0 6px 2px!important}}
.fcount{{font-size:.85rem;color:var(--muted);margin:0 0 8px 2px!important}}
.fempty{{text-align:center;color:var(--muted);padding:18px 0}}
.fempty[hidden]{{display:none}}
.filters{{display:flex;flex-wrap:wrap;gap:6px;padding:0 0 10px}}
.filters button{{min-height:44px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:600 .9rem var(--body);cursor:pointer}}
.filters button[aria-pressed="true"]{{background:var(--accent);border-color:var(--accent);color:var(--on)}}
.vnname{{color:var(--muted);font-size:.9rem;margin-top:2px!important}}
.price{{font-size:.95rem}}
.place .tag{{font-size:.85rem;font-weight:600;color:var(--accent)}}
.bib{{margin:6px 0 2px;display:flex;flex-wrap:wrap;gap:6px}}.bib>span{{display:inline-block;font-size:.85rem;font-weight:600;padding:3px 12px;border-radius:999px;background:var(--hot-bg);color:var(--hot)}}
.bib>span.sp,.spleg .sp{{display:inline-block;font-size:.85rem;font-weight:600;padding:3px 12px;border-radius:999px}}
.sp.mild{{background:var(--ok-bg);color:var(--ok)}}.sp.ask{{background:var(--plan-bg);color:var(--plan)}}.sp.herb{{background:var(--open-bg);color:var(--open)}}
.spleg{{list-style:none;margin:8px 0 0;padding:0;display:flex;flex-direction:column;gap:8px}}.spleg li .sp{{margin-bottom:2px}}
.spicebox{{background:var(--accent-soft)}}.spicebox .say{{display:flex;flex-direction:column;gap:10px;margin-top:10px}}.spicebox .say p{{background:var(--bg);border-radius:12px;padding:10px 14px}}.spicebox .say b{{display:block;font-size:1.35rem;font-weight:700;color:var(--accent)}}
.michelin{{margin-top:12px;font-size:.92rem;color:var(--muted)}}
.place p{{margin-top:6px}}
.ph{{margin:10px 0 4px}}
.ph img{{display:block;width:100%;height:auto;border-radius:10px}}
.ph figcaption{{font-size:.75rem;color:var(--muted);margin-top:4px}}
.place .btn{{margin-top:14px;width:100%}}
.place .btn.alt{{background:var(--accent-soft);color:var(--accent)}}
.place .btn.alt+.btn{{margin-top:8px}}

.two .btn{{margin-top:0;width:auto}}
.place[hidden]{{display:none}}
</style>
<h2 id="ideas">{t("쉬는 날 아이디어","Rest-day ideas")}</h2>
<p class="muted" style="margin-bottom:10px">{t("12/26(토), 12/28(월), 12/29(화)는 정해진 일정이 없는 날입니다. 리조트에서 쉬어도 되고, 하고 싶은 것이 있으면 아래에서 고르세요. 밑줄 친 글자를 누르면 장소 설명으로 이동합니다.","Dec 26 (Sat), Dec 28 (Mon) and Dec 29 (Tue) have nothing fixed. Resting at the resort is fine, or pick something below. Tap any underlined word to jump to that place.")}</p>
<div class="stack">
  <section class="card idea"><h3>{t("시내 먹거리·쇼핑 데이","City food and shopping day")}</h3>
    <div class="meta"><span class="chip">{t("하루","Full day")}</span><span class="chip">{t("모두 함께","Everyone")}</span><span class="chip">{t("밴 대절","Hired van")}</span></div>
    <p>{t("분짜까 아침 → 담시장 → 롯데마트 → 넴느엉·반깐 간식 → 저녁 해산물 → 야시장. 토요일(12/26)에 가면 17:00 대성당 특전미사를 함께 넣을 수 있습니다.","Bun cha ca breakfast → Dam Market → Lotte Mart → nem nuong and banh can snacks → seafood dinner → night market. On Saturday (Dec 26) the 17:00 vigil Mass at the cathedral fits in too.")}</p></section>
  <section class="card idea"><h3>{t("북쪽 코스: 사원과 머드온천","North loop: temple and mud bath")}</h3>
    <div class="meta"><span class="chip">{t("하루","Full day")}</span><span class="chip">{t("걷는 구간 적음","Little walking")}</span><span class="chip">{t("비가 와도 가능","Works in rain")}</span></div>
    <p>{t("포나가르 사원 → 혼총곶 → 해산물 점심 → 아이리조트 머드온천. 머드온천은 1~2일 전에 예약합니다.","Po Nagar towers → Hon Chong → seafood lunch → I-Resort mud bath. Book the mud bath one or two days ahead.")}</p></section>
  <section class="card idea"><h3>{t("혼땀섬 데이패스","Hon Tam Island day pass")}</h3>
    <div class="meta"><span class="chip">{t("하루","Full day")}</span><span class="chip">{t("날씨 좋은 날만","Fine weather only")}</span></div>
    <p>{t("보트로 섬에 들어가 해변과 수영장에서 쉽니다. 43만 동, 머드 포함 54만 동 안팎.","A boat to the island for a day at its beach and pools. About 430,000 dong, or 540,000 with mud bath.")}</p></section>
  <section class="card idea"><h3>{t("100에그 머드온천","100 Egg mud bath")}</h3>
    <div class="meta"><span class="chip">{t("반나절","Half day")}</span><span class="chip">{t("숙소에서 가까움","Close to the resort")}</span></div>
    <p>{t("숙소에서 15~25분. 오전에 다녀오고 오후는 리조트에서 쉬는 날로 좋습니다.","15 to 25 minutes from the resort. Good for a morning out and an afternoon back at the resort.")}</p></section>
  <section class="card idea"><h3>{t("빈원더스","VinWonders")}</h3>
    <div class="meta"><span class="chip">{t("오후~저녁","Afternoon to evening")}</span><span class="chip">{t("원하는 사람만","Optional")}</span><span class="chip">{t("아이들","Kids")}</span></div>
    <p>{t("놀이공원과 워터파크. 16시 이후 입장권이 저렴하고 저녁 공연과 묶기 좋습니다.","Theme park and water park. The after-16:00 ticket is cheaper and pairs with the evening show.")}</p></section>
  <section class="card idea"><h3>{t("스파·마사지","Spa and massage")}</h3>
    <div class="meta"><span class="chip">{t("2~3시간","2 to 3 hours")}</span><span class="chip">{t("나눠서","Small groups")}</span></div>
    <p>{t("리조트 Ô Spa, 가까운 오션스파 깜란과 칼라 스파, 시내 센스파. 시내 스파가 리조트의 절반 이하 가격입니다.","Ô Spa at the resort, Ocean Spa Cam Ranh or Cala Spa nearby, or Sen Spa in the city. City spas cost less than half the resort price.")}</p></section>
  <section class="card idea"><h3>{t("리조트 근처 해산물 저녁","Seafood dinner near the resort")}</h3>
    <div class="meta"><span class="chip">{t("저녁","Evening")}</span><span class="chip">{t("차로 10~20분","10 to 20 min by car")}</span></div>
    <p>{t("몽억, 쏨비엔, 타오티엔. 픽업해 주는 곳이 많아 시내까지 안 나가도 됩니다. 타오티엔은 옆에 마트가 있어 장보기와 묶기 좋습니다.","Mong Uoc, Xom Bien, Thao Thien. Many offer pickup, so no trip into the city is needed. Thao Thien has a mart next door, handy for groceries.")}</p></section>
  <section class="card idea"><h3>{t("호핑투어","Island-hopping tour")}</h3>
    <div class="meta"><span class="chip">{t("하루","Full day")}</span><span class="chip">{t("날씨 좋은 날만","Fine weather only")}</span></div>
    <p>{t("배로 섬을 돌며 스노클링. 12월에는 파도로 취소될 수 있어 예보를 보고 전날 정합니다.","Snorkeling by boat around the islands. December trips can be cancelled for waves, so decide the day before from the forecast.")}</p></section>
  <section class="card idea"><h3>{t("리조트에서 쉬는 날","A rest day at the resort")}</h3>
    <div class="meta"><span class="chip">{t("하루","Full day")}</span><span class="chip">{t("모두 함께","Everyone")}</span></div>
    <p>{t("빌라 풀, 해변 요가(수·금 16:30), 카약, 키즈클럽, 테니스. 아무것도 안 하는 날도 필요합니다.","Villa pool, beach yoga (Wed and Fri 16:30), kayaks, kids club, tennis. A do-nothing day is worth having too.")}</p></section>
</div>

<style>
.list{{margin:10px 0 0;padding-left:1.1em;display:flex;flex-direction:column;gap:8px}}
.rate{{width:100%;border-collapse:collapse;margin-top:10px;font-variant-numeric:tabular-nums}}
.rate th,.rate td{{text-align:right;padding:10px 4px;border-bottom:1px solid var(--line)}}
.rate th{{font-size:.85rem;color:var(--muted)}}
.rate td:first-child,.rate th:first-child{{text-align:left;font-weight:600}}
</style>
<h2 id="places">{t("갈 곳과 식당","Places and food")}</h2>
<p class="muted" style="margin-bottom:10px">{t("가격은 대략적인 참고치이고, 영업시간은 가기 전에 확인하세요. 버튼을 누르면 구글맵이 열리고, 장소 화면 맨 위의 사진을 누르면 사진을 더 볼 수 있습니다. 이름 아래 회색 글씨는 현지 이름이라 기사님께 보여 주면 됩니다.","Prices are rough guides, and please check opening hours before you go. The button opens Google Maps. Tap the picture at the top of the place screen to see more photos. The grey line under each name is the local name, handy to show a driver.")}</p>
<div class="fbox">
<p class="flab">{t("어디서","Where")}</p>
<div class="filters" data-g="a" role="group" aria-label="어디서 Where">
  <button type="button" data-f="all" aria-pressed="true">{t("전체","All")}</button>
  <button type="button" data-f="near" aria-pressed="false">{t("숙소 근처·깜란","Near resort · Cam Ranh")}</button>
  <button type="button" data-f="city" aria-pressed="false">{t("시내","City")}</button>
  <button type="button" data-f="north" aria-pressed="false">{t("시내 북쪽","North")}</button>
  <button type="button" data-f="sea" aria-pressed="false">{t("섬·바다","Islands")}</button>
</div>
<p class="flab">{t("무엇","What")}</p>
<div class="filters" data-g="c" role="group" aria-label="무엇 What">
  <button type="button" data-f="all" aria-pressed="true">{t("전체","All")}</button>
  <button type="button" data-f="food" aria-pressed="false">{t("식당","Meals")}</button>
  <button type="button" data-f="snack" aria-pressed="false">{t("간식·카페","Snacks, cafes")}</button>
  <button type="button" data-f="see" aria-pressed="false">{t("구경·놀이","Sights, fun")}</button>
  <button type="button" data-f="spa" aria-pressed="false">{t("온천·스파·네일","Mud bath, spa, nails")}</button>
  <button type="button" data-f="shop" aria-pressed="false">{t("쇼핑","Shopping")}</button>
</div>
<p class="fcount" id="fcount" aria-live="polite"></p>
</div>
<p class="fempty" id="fempty" hidden>{t("고른 조건에 맞는 곳이 없어요. 다른 버튼을 눌러 보세요.","Nothing matches. Try another button.")}</p>
<div class="stack" id="placeList">
{"".join(places)}
</div>

<h2 id="shop">{t("쇼핑","Shopping")}</h2>
<div class="stack">
  <section class="card"><h3>{t("어디서 살까","Where to shop")}</h3>
  {ul([("<b>롯데마트 (골드코스트몰)</b> · 정찰제, 카드 가능, 에어컨. 선물과 빌라 간식을 한 번에. 생수 1.5L가 1만 동 정도라 리조트보다 훨씬 쌉니다.","<b>Lotte Mart (Gold Coast Mall)</b> · Fixed prices, cards accepted, air-conditioned. Gifts and villa snacks in one stop. A 1.5 L water is about 10,000 dong, far cheaper than at the resort."),
       ("<b>담시장</b> · 건어물, 커피, 캐슈넛, 말린 망고. 부른 값의 40~50%부터 흥정하고 현금을 준비하세요. 오전이 좋습니다.","<b>Dam Market</b> · Dried seafood, coffee, cashews, dried mango. Start bargaining at 40 to 50% of the asking price and bring cash. Mornings are best."),
       ("<b>야시장</b> · 17:00~23:00. 저녁 산책 겸 기념품과 간식.","<b>Night market</b> · 17:00 to 23:00. Souvenirs and snacks on an evening walk.")])}
  </section>
  <section class="card"><h3>{t("많이 사 오는 것","What people bring home")}</h3>
  {ul([("<b>커피</b> · G7, 쭝응우옌 같은 믹스커피와 원두.","<b>Coffee</b> · Instant mixes and beans such as G7 and Trung Nguyen."),
       ("<b>코코넛 커피 믹스</b> · 파란 상자의 아치카페 코코넛 카푸치노. 코코넛 커피를 집에서 타 마실 수 있습니다.","<b>Coconut coffee mix</b> · Archcafe Coconut Cappuccino, in the blue box. Coconut coffee you can make at home."),
       ("<b>코코넛 과자</b> · 코코넛 크래커(롯데마트 자체 상품, THD)와 코코넛칩. 크래커는 낱개 포장이고 10개에 2만 동대.","<b>Coconut snacks</b> · Coconut crackers (Lotte Mart's own brand, THD) and coconut chips. The crackers are individually wrapped, a little over 20,000 dong for ten."),
       ("<b>남프엉 과자</b> · 시내 남프엉 빵집의 코코넛 쿠키, 망고 펑리수, 커피 코코넛칩. 상자 포장이라 선물로 좋습니다.","<b>Nam Phuong sweets</b> · Coconut cookies, mango cakes and coffee coconut chips from Nam Phuong Bakery in the city. Boxed, so good as gifts."),
       ("<b>망고젤리</b> · 체리쉬, 탑젤리. 개별 포장이라 나눠 주기 좋습니다.","<b>Mango jelly</b> · Cherish and Top Jelly brands. Individually wrapped, easy to share."),
       ("<b>건과일</b> · 건망고, 잭프루트칩.","<b>Dried fruit</b> · Dried mango, jackfruit chips."),
       ("<b>견과류</b> · 캐슈넛, 마카다미아. 선물로 좋습니다. 예쁜 통에 든 것보다 비닐로 진공 포장된 것이 더 신선하고 맛있습니다.","<b>Nuts</b> · Cashews and macadamias. A good gift. Vacuum-sealed plastic packs are fresher and tastier than the pretty tins."),
       ("<b>한치·쥐포</b> · 나트랑은 바닷가라 말린 한치, 마른오징어, 쥐포 같은 건어물이 유명합니다. 맥주 안주로 좋고, 담시장과 쏨모이 시장에서 무게로 달아 팝니다. 가격은 흥정하세요. 한치는 시장보다 시내 한인 식당 <a href=\"https://www.google.com/maps/search/?api=1&amp;query=Hanju+k-food+43A+%C4%90%E1%BB%91ng+%C4%90a+Nha+Trang\" target=\"_blank\" rel=\"noopener\">한주분식(Hanju K-Food, 43A Đống Đa)</a>에서 주문받아 파는 것이 품질이 가장 좋습니다.","<b>Dried squid and filefish jerky</b> · Being a seaside city, Nha Trang is known for dried cuttlefish, dried squid and filefish jerky. Great with beer. Dam Market and Xom Moi Market sell them by weight, and prices are negotiable. For dried cuttlefish, the best quality comes from <a href=\"https://www.google.com/maps/search/?api=1&amp;query=Hanju+k-food+43A+%C4%90%E1%BB%91ng+%C4%90a+Nha+Trang\" target=\"_blank\" rel=\"noopener\">Hanju K-Food (43A Đống Đa)</a>, a Korean restaurant in the city that takes orders, rather than the markets."),
       ("<b>통후추, 차, 초콜릿</b> · 푸꾸옥 통후추, 연꽃차·자스민차, 마루 초콜릿.","<b>Pepper, tea, chocolate</b> · Phu Quoc peppercorns, lotus and jasmine tea, Marou chocolate."),
       ("<b>쌀국수와 소스</b> · 인스턴트 쌀국수, 칠리소스.","<b>Noodles and sauces</b> · Instant pho, chili sauce.")])}
  </section>
  <section class="card"><h3>{t("약국·화장품에서 많이 사는 것","Popular pharmacy and skincare buys")}</h3>
  <p class="muted" style="margin-top:6px">{t("시내에 약국(Nhà thuốc, 초록 십자 간판)이 많습니다. 롯데마트에는 없는 것도 있습니다.","The city has many pharmacies (Nhà thuốc, green cross sign). Some of these items are not sold at Lotte Mart.")}</p>
  {ul([("<b>비판텐 (Bepanthen)</b> · 보습·진정 연고. 한국보다 훨씬 싸서 가장 많이 사 옵니다. 연고는 1개 6만~7만 동이고, 로션·크림·밤 종류도 있습니다.","<b>Bepanthen</b> · A soothing, moisturizing ointment. Much cheaper than in Korea, so it is the most popular buy. The ointment is about 60,000 to 70,000 dong, and it also comes as a lotion, cream and balm."),
       ("<b>바세린 바디로션</b> · 글루타히야(Gluta-Hya) 세럼 바디로션이 동남아 쇼핑 품목으로 인기입니다. 마트와 화장품 매장에서 찾아보세요.","<b>Vaseline body lotion</b> · The Gluta-Hya serum body lotion is a popular Southeast Asia buy. Look for it at marts and beauty stores."),
       ("<b>스트렙실 (Strepsils)</b> · 목이 칼칼할 때 녹여 먹는 사탕형 목감기약.","<b>Strepsils</b> · Throat lozenges for a scratchy throat."),
       ("<b>치약</b> · 센소다인, 달리. 한국의 절반 수준입니다. 마트에서도 팝니다.","<b>Toothpaste</b> · Sensodyne and Darlie, about half the Korean price. Marts sell these too."),
       ("<b>코코넛 오일</b> · 닥터코코 같은 버진 코코넛 오일.","<b>Coconut oil</b> · Virgin coconut oil such as the Dr. Coco brand."),
       ("약은 본인이 쓸 만큼만 사고, 성분과 사용법을 확인하세요.","Buy medicine only in amounts for personal use, and check the ingredients and directions.")])}
  </section>
  <section class="card"><h3>{t("짐 쌀 때","Packing it home")}</h3>
  {ul([("젤리와 소스는 생각보다 무겁습니다. 수하물 무게를 확인하세요.","Jelly and sauces are heavier than they look. Watch your baggage weight."),
       ("소스 같은 액체류는 부치는 짐에 넣어야 합니다.","Liquids such as sauces must go in checked bags."),
       ("미국으로 돌아가는 가족은 생과일과 육류 가공품을 가져갈 수 없습니다.","Family flying back to the US can't bring fresh fruit or meat products.")])}
  </section>
</div>

<h2 id="tips">{t("현지 팁","Local tips")}</h2>
<div class="stack">
  <section class="card spicebox" id="phrases"><h3>{t("자주 쓰는 베트남어","Handy Vietnamese")}</h3>
  <p class="muted" style="margin-top:4px">{t("직원에게 화면을 보여 줘도 됩니다.","You can also show this screen to the staff.")}</p>
  <div class="say">
    <p><span><b lang="vi">Xin chào</b>{t("신 짜오 · 안녕하세요","\"sin chow\" · Hello")}</span></p>
    <p><span><b lang="vi">Cảm ơn</b>{t("깜 언 · 감사합니다","\"gahm un\" · Thank you")}</span></p>
    <p><span><b lang="vi">Bao nhiêu tiền?</b>{t("바오 니에우 띠엔 · 얼마예요?","\"bow nyew tee-en\" · How much is it?")}</span></p>
    <p><span><b lang="vi">Tính tiền</b>{t("띤 띠엔 · 계산해 주세요","\"tin tee-en\" · The bill, please")}</span></p>
  </div>
  <p class="muted" style="margin-top:10px">{t("고수 빼 주세요, 맵지 않게 해 주세요는 꼭 먹어볼 것의 향신료 상자에 있어요.","No cilantro and Not spicy are in the spice box under Must-eats.")}</p>
  </section>
  <section class="card"><h3>{t("날씨와 옷","Weather and clothes")}</h3>
  {ul([("낮 27~28°C, 밤 22~23°C. 우기 끝자락이라 소나기가 지나갈 수 있습니다.","27 to 28°C by day, 22 to 23°C at night. It is the tail of the rainy season, so expect passing showers."),
       ("반팔에 얇은 긴팔 겉옷, 접이식 우산, 모기 기피제.","Short sleeves plus a light long-sleeve layer, a folding umbrella and mosquito repellent."),
       ("바다는 파도가 거친 날이 많습니다. 물놀이는 수영장 위주로 생각하세요.","The sea is often rough. Plan on the pools for swimming."),
       ("해가 나면 자외선이 강합니다. 선크림, 모자, 선글라스.","The sun is strong when it comes out. Sunscreen, hat, sunglasses.")])}
  </section>
  <section class="card" id="rate"><h3>{t("환율 (대략)","Exchange rate (rough)")}</h3>
  <p class="muted" style="margin-top:6px">{t("2026년 12월 기준 어림값입니다. 환율은 매일 조금씩 바뀝니다.","Rounded figures as of December 2026. Rates move a little every day.")}</p>
  <table class="rate"><thead><tr><th>{t("베트남 동","Dong (VND)")}</th><th>{t("미국 달러","US dollars")}</th><th>{t("한국 원","Korean won")}</th></tr></thead><tbody>
  <tr><td>1,000,000</td><td>$38</td><td>{t("5만 5천 원","₩55,000")}</td></tr>
  <tr><td>500,000</td><td>$19</td><td>{t("2만 7천 원","₩27,000")}</td></tr>
  <tr><td>200,000</td><td>$7.70</td><td>{t("1만 1천 원","₩11,000")}</td></tr>
  <tr><td>100,000</td><td>$3.80</td><td>{t("5,500원","₩5,500")}</td></tr>
  </tbody></table>
  {ul([("<b>달러로 빨리 계산하기</b> · 0을 세 개 떼고 4를 곱하면 센트입니다. 100,000동 → 100 × 4 = 400센트 = 4달러.","<b>Quick math to dollars</b> · Drop three zeros and multiply by 4 to get cents. 100,000 dong → 100 × 4 = 400 cents = 4 dollars."),
       ("<b>원으로 빨리 계산하기</b> · 20으로 나누면 대략 원입니다. 100,000동 → 약 5,000원.","<b>Quick math to won</b> · Divide by 20 for a rough figure in won. 100,000 dong → about 5,000 won."),
       ("1달러는 약 26,000동입니다.","1 US dollar is about 26,000 dong.")])}
  </section>
  <section class="card"><h3>{t("이동과 돈","Getting around and money")}</h3>
  {ul([("택시는 길에서 잡지 말고 <b>Grab</b>이나 <b>Green SM</b> 앱으로 부르세요. 요금이 미리 정해집니다.","Call taxis with the <b>Grab</b> or <b>Green SM</b> app instead of hailing on the street. The fare is fixed in advance."),
       ("<b>inDrive</b>(인드라이브)라는 앱도 있습니다. 내가 요금을 먼저 적으면 기사가 받아들이거나 다른 값을 부르는 방식이고, 요금은 현금으로 기사에게 직접 냅니다. Grab이 잘 안 잡힐 때 써 볼 만합니다. 너무 낮게 부르면 기사가 잘 받지 않습니다.","There is also an app called <b>inDrive</b>. You suggest a fare and the driver accepts it or offers another price. You pay the driver in cash. Worth trying when Grab is hard to get. Drivers often turn down very low offers."),
       ("<b>Delivery K</b>(배달K)는 한국어로 쓰는 배달 앱입니다. 나트랑 식당 음식, 장보기, 약국, 세탁, 마사지 예약까지 됩니다. 결제는 주로 받을 때 현금이나 계좌이체이고 카드는 안 될 때가 많습니다. 리조트(깜란)까지 배달되는지는 앱에서 주소를 넣어 확인해 보세요.","<b>Delivery K</b> is a Korean-language delivery app. It covers Nha Trang restaurants, groceries, pharmacy, laundry and massage bookings. Payment is mostly cash on delivery or bank transfer; cards often don't work. Enter the resort address (Cam Ranh) in the app to see whether it delivers there."),
       ("숙소에서 시내까지 편도 30~40분, 4인승 25만~35만 동, 7인승 35만 동 안팎입니다. 10명이 다 같이 움직이는 날은 밴을 하루 빌립니다.","The resort to the city is 30 to 40 minutes one way: about 250,000 to 350,000 dong for a 4-seater, around 350,000 for a 7-seater. On days when all ten of us go, we hire a van for the day."),
       ("숙소가 시내에서 떨어져 있어 돌아올 차가 잘 안 잡힐 수 있습니다. 시내에 나갈 때는 돌아오는 방법을 먼저 정하세요.","The resort is outside the city, so a ride back can be hard to find. Decide how you will return before heading into town."),
       ("베트남 동은 0이 많습니다. 26,000동이 약 1달러, 100,000동이 약 4달러입니다. 지폐를 낼 때 0의 개수를 확인하세요.","Dong notes have many zeros. 26,000 dong is about 1 US dollar, and 100,000 dong about 4. Count the zeros when you pay."),
       ("항공편이 지연되면 리조트 핫라인으로 알려야 픽업 차량이 기다립니다.","If the flight is delayed, tell the resort hotline so the pickup bus waits.")])}
  </section>
</div>
  <section class="card"><h3>{t("아플 때","If someone is unwell")}</h3>
  {ul([("<b>Vinmec 국제병원</b> · 나트랑 시내, 24시간 응급실.","<b>Vinmec International Hospital</b> · In Nha Trang city, with a 24-hour emergency room."),
       ("리조트 리셉션에 먼저 알리면 차량을 불러 줍니다.","Tell resort reception first and they will arrange a car.")])}
  <p style="margin-top:14px"><a class="btn" href="{gmap("Vinmec Nha Trang International Hospital")}" target="_blank" rel="noopener">{MAPBTN}</a></p>
  </section>
</div>

<p style="margin:28px 0 12px;text-align:center"><a class="btn" href="#summary">{t("맨 위로","Back to top")}</a></p>
<p class="muted" style="margin:0 0 90px;text-align:center">{t("2026.12.12 기준. 내용은 계속 업데이트됩니다. · 작성자 성기애","As of Dec 12, 2026. This page will keep being updated. · Written by Kiae Seong")}</p>
</main>

<script>
(function(){{
  var root=document.documentElement,big=document.getElementById('bigBtn'),ko=document.getElementById('langKo'),en=document.getElementById('langEn');
  function get(k){{try{{return localStorage.getItem(k);}}catch(e){{return null;}}}}
  function set(k,v){{try{{localStorage.setItem(k,v);}}catch(e){{}}}}
  function setLang(l){{var e=l==='en';root.classList.toggle('en',e);root.lang=e?'en':'ko';ko.setAttribute('aria-pressed',e?'false':'true');en.setAttribute('aria-pressed',e?'true':'false');dday();}}
  function setBig(on){{root.classList.toggle('big',on);big.setAttribute('aria-pressed',on?'true':'false');}}
  function dday(){{
    try{{
      var p=new Intl.DateTimeFormat('en-CA',{{timeZone:'Asia/Seoul',year:'numeric',month:'2-digit',day:'2-digit'}}).format(new Date()).split('-');
      var today=Date.UTC(+p[0],+p[1]-1,+p[2]),start=Date.UTC(2026,11,23),end=Date.UTC(2026,11,30);
      var d=Math.round((start-today)/864e5),el=document.getElementById('dday'),e=root.classList.contains('en');
      if(d>0)el.textContent=e?(d+(d===1?' day':' days')+' until we leave'):('출발까지 D-'+d);
      else if(today<=end)el.textContent=e?('Day '+(1-d)+' of the trip'):('여행 '+(1-d)+'일째');
      else el.textContent='';
    }}catch(x){{}}
  }}
  var saved=get('nt-lang');
  setLang(saved||'ko');
  if(get('nt-big')==='1')setBig(true);
  ko.addEventListener('click',function(){{setLang('ko');set('nt-lang','ko');}});
  en.addEventListener('click',function(){{setLang('en');set('nt-lang','en');}});
  big.addEventListener('click',function(){{var on=!root.classList.contains('big');setBig(on);set('nt-big',on?'1':'0');}});
  var tb=document.querySelectorAll('[data-theme-btn]');
  function setTheme(v){{if(v==='light'||v==='dark')root.setAttribute('data-theme',v);else{{v='auto';root.removeAttribute('data-theme');}}tb.forEach(function(b){{b.setAttribute('aria-pressed',b.getAttribute('data-theme-btn')===v?'true':'false');}});}}
  setTheme(get('nt-theme'));
  tb.forEach(function(b){{b.addEventListener('click',function(){{var v=b.getAttribute('data-theme-btn');setTheme(v);set('nt-theme',v);}});}});
  document.querySelectorAll('.check input').forEach(function(c){{
    if(get('nt-'+c.id)==='1')c.checked=true;
    c.addEventListener('change',function(){{set('nt-'+c.id,c.checked?'1':'0');}});
  }});
  var fs=document.querySelectorAll('.filters button'),ps=document.querySelectorAll('.place'),sel={{a:'all',c:'all'}};
  function applyF(){{var n=0;ps.forEach(function(p){{var ok=(sel.a==='all'||p.getAttribute('data-a')===sel.a)&&(sel.c==='all'||p.getAttribute('data-c').split(' ').indexOf(sel.c)>-1);p.hidden=!ok;if(ok)n++;}});
    var e=root.classList.contains('en');document.getElementById('fcount').textContent=e?(n+' places'):(n+'곳');document.getElementById('fempty').hidden=n>0;}}
  function resetF(){{sel={{a:'all',c:'all'}};fs.forEach(function(x){{x.setAttribute('aria-pressed',x.getAttribute('data-f')==='all'?'true':'false');}});applyF();}}
  document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href^="#p-"]');if(a)resetF();}},true);
  fs.forEach(function(b){{b.addEventListener('click',function(){{
    var g=b.parentNode.getAttribute('data-g');sel[g]=b.getAttribute('data-f');
    b.parentNode.querySelectorAll('button').forEach(function(x){{x.setAttribute('aria-pressed',x===b?'true':'false');}});
    applyF();
  }});}});
  applyF();
  document.getElementById('langKo').addEventListener('click',applyF);document.getElementById('langEn').addEventListener('click',applyF);
}})();
</script>
</body>
</html>
'''
import os as _os
_here=_os.path.dirname(_os.path.abspath(__file__))
exec(open(_os.path.join(_here,'post.py'),encoding='utf-8').read())
exec(open(_os.path.join(_here,'weather.py'),encoding='utf-8').read())
exec(open(_os.path.join(_here,'news.py'),encoding='utf-8').read())
exec(open(_os.path.join(_here,'chat.py'),encoding='utf-8').read())
_os.makedirs(_os.path.join(_here,'site'),exist_ok=True)
open(_os.path.join(_here,'site','index.html'),'w',encoding='utf-8').write(page)
print(len(page))
