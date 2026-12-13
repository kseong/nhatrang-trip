import re
KO_EN_PLAN=[
 ("나트랑 대성당","p-nha-trang-cathedral"),("대성당","p-nha-trang-cathedral"),("Nha Trang Cathedral","p-nha-trang-cathedral"),("cathedral","p-nha-trang-cathedral"),
 ("담시장","p-dam-market"),("Dam Market","p-dam-market"),
 ("코코네일앤스파","p-coco-nail-spa"),("Coco Nail &amp; Spa","p-coco-nail-spa"),("올라 카페","p-ola-cafe"),("Ola Cafe","p-ola-cafe"),("카피바라 카페","p-capybara-cafe"),("Capybara Cafe","p-capybara-cafe"),
 ("스파럭스 라이트","p-spa-lux-lite"),("Spa Lux Lite","p-spa-lux-lite"),("갈리나 호텔 스파","p-galina-hotel-spa"),("Galina Hotel Spa","p-galina-hotel-spa"),("그린 이발소","p-green-barbershop"),("Green Barbershop","p-green-barbershop"),
 ("롯데마트","p-lotte-mart-gold-coast-mall"),("Lotte Mart","p-lotte-mart-gold-coast-mall"),
 ("야시장","p-nha-trang-night-market"),("night market","p-nha-trang-night-market"),
 ("포나가르 사원","p-po-nagar-cham-towers"),("Po Nagar towers","p-po-nagar-cham-towers"),
 ("혼총곶","p-hon-chong-promontory"),("Hon Chong","p-hon-chong-promontory"),
 ("아이리조트 머드온천","p-i-resort-mud-bath"),("I-Resort mud bath","p-i-resort-mud-bath"),
 ("100에그 머드온천","p-100-egg-mud-bath"),("100 Egg mud bath","p-100-egg-mud-bath"),
 ("혼땀섬 데이패스","p-hon-tam-island-day-pass"),("Hon Tam Island day pass","p-hon-tam-island-day-pass"),
 ("빈원더스","p-vinwonders-nha-trang"),("VinWonders","p-vinwonders-nha-trang"),
 ("호핑투어","p-island-hopping-tour"),("Island-hopping tour","p-island-hopping-tour"),
 ("오션스파 깜란","p-ocean-spa-cam-ranh"),("Ocean Spa Cam Ranh","p-ocean-spa-cam-ranh"),
 ("센스파","p-sen-spa"),("Sen Spa","p-sen-spa"),
 ("몽억","p-mong-uoc"),("Mong Uoc","p-mong-uoc"),("쏨비엔","p-xom-bien"),("Xom Bien","p-xom-bien"),("타오티엔","p-thao-thien"),("Thao Thien","p-thao-thien"),
 ("분짜까","eat"),("Bun cha ca","eat"),("넴느엉","eat"),("nem nuong","eat"),("반깐","eat"),("banh can","eat"),
 ("쉬는 날 아이디어","ideas"),("rest-day ideas","ideas"),
 ("쿠킹클래스","r-todo"),("Cooking class","r-todo"),("해변 요가","r-todo"),("beach yoga","r-todo"),("Ô Spa","r-todo"),("키즈클럽","r-todo"),("kids club","r-todo"),
 ("룸서비스","r-room"),("Room service","r-room"),("room service","r-room"),
 ("La Baia","r-food"),("Kitchen by the Sea","r-food"),
]
EAT=[("포한푹","p-pho-hanh-phuc-clay-pot-pho"),("Pho Hanh Phuc","p-pho-hanh-phuc-clay-pot-pho"),("콩카페","p-cong-caphe"),("Cong Caphe","p-cong-caphe"),("당반꾸옌","p-nem-nuong-dang-van-quyen"),("Dang Van Quyen","p-nem-nuong-dang-van-quyen"),
 ("응우옌로안","p-bun-ca-nguyen-loan"),("Nguyen Loan","p-bun-ca-nguyen-loan"),("롯데마트","p-lotte-mart-gold-coast-mall"),("Lotte Mart","p-lotte-mart-gold-coast-mall")]
SHOP=[("남프엉 빵집","p-nam-phuong-bakery"),("Nam Phuong Bakery","p-nam-phuong-bakery"),("롯데마트 (골드코스트몰)","p-lotte-mart-gold-coast-mall"),("Lotte Mart (Gold Coast Mall)","p-lotte-mart-gold-coast-mall"),("담시장","p-dam-market"),("Dam Market","p-dam-market"),("야시장","p-nha-trang-night-market"),("Night market","p-nha-trang-night-market")]
def linkify(seg,terms):
    d=dict(terms)
    rx=re.compile("|".join(re.escape(k) for k in sorted(d,key=len,reverse=True)))
    out=[];skip=0
    for tok in re.split(r'(<[^>]+>)',seg):
        if tok.startswith('<'):
            m=re.match(r'<(/?)(a|style|h2|button)\b',tok)
            if m: skip+= -1 if m.group(1) else 1
            out.append(tok)
        elif skip>0 or not tok.strip(): out.append(tok)
        else: out.append(rx.sub(lambda m:f'<a class="in" href="#{d[m.group(0)]}">{m.group(0)}</a>',tok))
    return "".join(out)
def section(page,a,b,terms):
    i=page.index(a); j=page.index(b,i)
    return page[:i]+linkify(page[i:j],terms)+page[j:]
page=section(page,'<h2 id="plan">','<h2 id="resort">',KO_EN_PLAN)
page=section(page,'<h2 id="ideas">','<h2 id="places">',KO_EN_PLAN)
page=section(page,'<h2 id="eat">','<h2 id="ideas">',EAT)
page=section(page,'<h2 id="shop">','<h2 id="tips">',SHOP)
ids=set(re.findall(r'id="([^"]+)"',page))
missing=sorted(set(re.findall(r'href="#([^"]+)"',page))-ids)
assert not missing,missing

EMOJI={"summary":"✈️","prep":"✅","plan":"📅","ideas":"💡","resort":"🏝️","where":"🗺️","eat":"🍜","places":"📍","shop":"🛍️","rate":"💱","tips":"🧭"}
for _k,_e in EMOJI.items():
    page=page.replace(f'<h2 id="{_k}">',f'<h2 id="{_k}"><span aria-hidden="true">{_e}</span> ')
    _a=f'<a href="#{_k}">'
    assert page.count(_a)==1,_k
    page=page.replace(_a,f'<a href="#{_k}"><span aria-hidden="true">{_e}</span>&nbsp;')
page=page.replace('<section class="card" id="rate"><h3>','<section class="card" id="rate"><h3><span aria-hidden="true">💱</span> ')

# --- floating menu sheet ---
_i=page.index('<nav class="tabs" id="menu"'); _j=page.index('</nav>',_i)
_links=re.search(r'<div>(.*)</div>',page[_i:_j],flags=re.S).group(1).strip()
_btn_old=re.search(r'<a class="totop" href="#menu">.*?</a>',page,flags=re.S).group(0)
_sheet=('<div class="shade" id="shade" hidden></div>'
 '<div class="sheet" id="sheet" hidden role="dialog" aria-label="목차 Menu"><div class="sheetgrid">'+_links+'</div>'
 '<div class="sheetset">'
 '<button class="ghost" id="bigBtn" type="button" aria-pressed="false"><span class="ko" lang="ko">글자 크게</span><span class="en" lang="en">Larger text</span></button>'
 '<div class="seg" role="group" aria-label="화면 Display">'
 '<button type="button" data-theme-btn="auto" aria-pressed="true"><span class="ko" lang="ko">자동</span><span class="en" lang="en">Auto</span></button>'
 '<button type="button" data-theme-btn="light" aria-pressed="false"><span class="ko" lang="ko">밝게</span><span class="en" lang="en">Light</span></button>'
 '<button type="button" data-theme-btn="dark" aria-pressed="false"><span class="ko" lang="ko">어둡게</span><span class="en" lang="en">Dark</span></button>'
 '</div></div></div>'
 '<a class="upbtn" id="upBtn" href="#" hidden aria-label="맨 위로 Back to top"><span aria-hidden="true">↑</span><span class="ko" lang="ko">맨 위로</span><span class="en" lang="en">Top</span></a>'
 '<a class="totop" id="menuBtn" href="#menu" aria-expanded="false"><span class="mopen"><span class="ko" lang="ko">☰ 목차</span><span class="en" lang="en">☰ Menu</span></span><span class="mclose"><span class="ko" lang="ko">✕ 닫기</span><span class="en" lang="en">✕ Close</span></span></a>')
page=page.replace(_btn_old,_sheet)
_css="""#menuBtn{z-index:9}
.upbtn{position:fixed;right:14px;bottom:78px;z-index:6;min-height:48px;padding:0 16px;display:inline-flex;align-items:center;gap:6px;border-radius:999px;background:var(--bg);color:var(--accent);border:1px solid var(--line);font-weight:600;font-size:.95rem;text-decoration:none;box-shadow:0 4px 14px rgba(0,0,0,.12)}
.upbtn[hidden]{display:none}
.totop .mclose,.totop[aria-expanded="true"] .mopen{display:none}
.totop[aria-expanded="true"] .mclose{display:inline}
.shade{position:fixed;inset:0;background:rgba(0,0,0,.4);z-index:7}
.sheet{position:fixed;left:0;right:0;bottom:0;z-index:8;max-width:580px;margin:0 auto;background:var(--bg);border-radius:18px 18px 0 0;padding:18px 16px 86px;box-shadow:0 -6px 24px rgba(0,0,0,.25)}
.sheetgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.sheetgrid a{min-height:52px;display:flex;align-items:center;padding:0 14px;border-radius:12px;background:var(--surface);color:var(--ink);text-decoration:none;font-weight:600}
.shade[hidden],.sheet[hidden]{display:none}
.sheetset{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-top:14px;padding-top:14px;border-top:1px solid var(--line)}
.sheetset .seg{background:var(--surface)}
"""
page=page.replace('</style>\n</head>',_css+'</style>\n</head>',1)
assert _css in page
_js="""
  var mb=document.getElementById('menuBtn'),sh=document.getElementById('sheet'),sd=document.getElementById('shade');
  function menu(open){sh.hidden=!open;sd.hidden=!open;mb.setAttribute('aria-expanded',open?'true':'false');if(typeof upShow==='function')upShow();}
  mb.addEventListener('click',function(e){e.preventDefault();menu(sh.hidden);});
  var ub=document.getElementById('upBtn');
  function upShow(){ub.hidden=window.scrollY<600||!sh.hidden;}
  window.addEventListener('scroll',upShow,{passive:true});upShow();
  ub.addEventListener('click',function(e){e.preventDefault();window.scrollTo({top:0,behavior:'smooth'});if(location.hash)history.replaceState(null,'',location.pathname+location.search);});
  sd.addEventListener('click',function(){menu(false);});
  sh.addEventListener('click',function(e){if(e.target.closest('a'))menu(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')menu(false);});
"""
_m="  var fs=document.querySelectorAll('.filters button')"
assert page.count(_m)==1
page=page.replace(_m,_js+_m)

# --- collapsible sections ---
_a=page.index('<main>')+len('<main>'); _b=page.index('</main>')
_body=page[_a:_b]
_f=_body.index('<p style="margin:28px 0 12px;text-align:center">')
_secs,_foot=_body[:_f],_body[_f:]
_parts=re.split(r'(?=<h2 id=")',_secs)
_out=[_parts[0]]
for _n,_part in enumerate(_parts[1:]):
    _m=re.match(r'(<h2 id="\w+">.*?</h2>)(.*)',_part,flags=re.S)
    _out.append('<details class="sec"'+(' open' if _n==0 else '')+'><summary>'+_m.group(1)+'</summary>'+_m.group(2)+'</details>\n')
_foot=_foot.replace('<p style="margin:28px 0 12px;text-align:center"><a class="btn" href="#summary">','<p style="margin:28px 0 12px;text-align:center"><a class="btn" href="#menu">')
page=page[:_a]+"".join(_out)+_foot+page[_b:]
_css2="""details.sec{border-bottom:1px solid var(--line)}
details.sec>summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:64px;padding:6px 0}
details.sec>summary::-webkit-details-marker{display:none}
details.sec>summary h2{margin:0;font-size:1.3rem}
details.sec>summary::after{content:"";flex:none;width:11px;height:11px;margin:0 12px 6px 0;border-right:2px solid var(--accent);border-bottom:2px solid var(--accent);transform:rotate(45deg)}
details.sec[open]>summary::after{transform:rotate(-135deg);margin-bottom:-6px}
details.sec[open]{padding-bottom:22px}
.allbtn{display:block;margin:14px auto 4px;min-height:44px;padding:0 16px;border:0;border-radius:999px;background:var(--surface);color:var(--muted);font:600 .88rem var(--body);cursor:pointer}
"""
page=page.replace('</style>\n</head>',_css2+'</style>\n</head>',1)
page=page.replace('<main>','<main>\n<button class="allbtn" id="allBtn" type="button" aria-pressed="false"><span class="ko" lang="ko">모두 펼치기 / 접기</span><span class="en" lang="en">Open all / close all</span></button>',1)
_js2="""
  var secs=document.querySelectorAll('details.sec');
  function reveal(id){var el=id&&document.getElementById(id);if(!el)return;var d=el.closest('details.sec');if(d)d.open=true;}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a)reveal(a.getAttribute('href').slice(1));},true);
  window.addEventListener('hashchange',function(){reveal(location.hash.slice(1));});
  reveal(location.hash.slice(1));
  document.getElementById('allBtn').addEventListener('click',function(){var any=false;secs.forEach(function(d){if(!d.open)any=true;});secs.forEach(function(d){d.open=any;});});
"""
page=page.replace(_m_marker:="  var fs=document.querySelectorAll('.filters button')",_js2+_m_marker,1)

# --- 꼭 먹어볼 것: 베트남어 음식 이름 옆 ▶ 듣기 ---
_a=page.index('<h2 id="eat">'); _b=page.index('<h2 id=',_a+5)
def _sayb(m): return m.group(0)+'<button type="button" class="saybtn" data-say="'+m.group(1)+'" hidden><span class="ko" lang="ko">▶ 듣기</span><span class="en" lang="en">▶ Listen</span></button>'
_seg,_n=re.subn(r'(?<=</b>)<span class="vn" lang="vi">([^<]+)</span>',_sayb,page[_a:_b])
assert _n>=8,_n
page=page[:_a]+_seg+page[_b:]
