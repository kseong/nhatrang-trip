# 날씨 (Open-Meteo, 키 없음). 바로가기 목록 바로 위에 항상 보인다.
# 첫 줄: 지금 날씨와 현지 시각. 둘째 줄: 여행 기간(12/23~30) 하루별 예보를 좌우로 넘겨 본다. 지나간 날은 빼고 오늘부터.
# 위치는 리조트(깜란 바이다이) 근처. 한국어는 섭씨, 영어는 화씨. gen.py 끝에서 chat.py 다음에 실행된다.
_wx_html = ('<section class="wx" id="wx" hidden aria-label="날씨 Weather">'
 '<div class="wxnow" id="wxNow"></div>'
 '<div class="wxrow" id="wxDays" tabindex="0" aria-label="여행 기간 예보 Trip forecast"></div>'
 '<p class="wxsrc"><span class="ko" lang="ko">리조트 근처 예보 · Open-Meteo · 옆으로 넘겨 보세요</span>'
 '<span class="en" lang="en">Near the resort · Open-Meteo · Swipe for more</span></p></section>')

_wx_css = """.wx{margin:18px max(16px,calc((100% - 548px) / 2)) 0;padding:16px 0 12px;border-radius:16px;background:var(--surface)}
.wx[hidden]{display:none}
.wxnow{display:flex;align-items:center;gap:12px;margin:0 16px 14px}
.wxnow .big{font-size:2rem;line-height:1;flex:none}
.wxnow .t1{font-weight:700;font-size:1.05rem;line-height:1.3}
.wxnow .t2{color:var(--muted);font-size:.85rem;line-height:1.4;margin-top:2px}
.wxrow{display:flex;gap:8px;overflow-x:auto;padding:2px 16px 8px;scroll-snap-type:x mandatory;scroll-padding:0 16px;-webkit-overflow-scrolling:touch;scrollbar-width:none}
.wxrow[hidden]{display:none}
.wxrow::-webkit-scrollbar{display:none}
.wxday{flex:0 0 auto;min-width:76px;scroll-snap-align:start;display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 12px 10px;border-radius:12px;background:var(--bg);white-space:nowrap;font-size:.88rem;line-height:1.2}
.wxday .d{font-weight:700;font-size:.9rem}
.wxday .w{color:var(--muted);font-size:.78rem}
.wxday .ic{font-size:1.5rem;line-height:1.2;margin:2px 0}
.wxday .tp{font-weight:600}
.wxday .rain{color:var(--plan);font-size:.8rem}
.wxday.none{color:var(--muted)}
.wxday.none .ic{opacity:.5}
.wxsrc{margin:6px 16px 0;font-size:.75rem;color:var(--muted)}
"""

_wx_js = """
(function(){
  var box=document.getElementById('wx');if(!box)return;
  var URL_='https://api.open-meteo.com/v1/forecast?latitude=12.0&longitude=109.21&current=temperature_2m,weather_code&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=Asia%2FHo_Chi_Minh&forecast_days=16';
  function W(c){
    if(c==null)return['·','',''];
    if(c===0)return['☀️','맑음','Clear'];
    if(c<=2)return['🌤️','구름 조금','Partly cloudy'];
    if(c===3)return['☁️','흐림','Cloudy'];
    if(c<=48)return['☁️','안개','Fog'];
    if(c<=57)return['🌦️','이슬비','Drizzle'];
    if(c<=67)return['🌧️','비','Rain'];
    if(c<=77)return['🌨️','눈','Snow'];
    if(c<=82)return['🌧️','소나기','Showers'];
    return['⛈️','뇌우','Storm'];
  }
  function T(ko,en){return '<span class="ko" lang="ko">'+ko+'</span><span class="en" lang="en">'+en+'</span>';}
  function C(v){return Math.round(v)+'°';}
  function F(v){return Math.round(v*9/5+32)+'°F';}
  function P(v){return v==null?'-':v;}
  var KD=['일','월','화','수','목','금','토'],ED=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  fetch(URL_).then(function(r){return r.json();}).then(function(d){
    var c=d.current,w=W(c.weather_code),dl=d.daily,rain=dl.precipitation_probability_max[0];
    var hm=(c.time||'').slice(11,16),h=+hm.slice(0,2),m=hm.slice(3,5);
    var ko12=(h<12?'오전 ':'오후 ')+((h%12)||12)+':'+m,en12=((h%12)||12)+':'+m+(h<12?' AM':' PM');
    document.getElementById('wxNow').innerHTML='<span class="big" aria-hidden="true">'+w[0]+'</span><div>'+
      '<div class="t1">'+T('나트랑 지금 '+C(c.temperature_2m)+' '+w[1],'Nha Trang now '+F(c.temperature_2m)+' '+w[2])+'</div>'+
      '<div class="t2">'+T('오늘 비 '+P(rain)+'% · 현지 '+ko12,'Rain today '+P(rain)+'% · local '+en12)+'</div></div>';
    var html='',today=(c.time||'').slice(0,10);
    for(var day=23;day<=30;day++){
      var key='2026-12-'+day,j=dl.time.indexOf(key),wd=new Date(key+'T00:00:00').getDay();
      if(key<today)continue; // 지나간 날은 안 보인다 (현지 날짜 기준)
      var head='<span class="d">'+T('12/'+day,'Dec '+day)+'</span><span class="w">'+T(KD[wd]+'요일',ED[wd])+'</span>';
      if(j<0||dl.weather_code[j]==null){html+='<div class="wxday none">'+head+'<span class="ic">🗓️</span><span class="tp">'+T('예보 전','Not yet')+'</span><span class="rain">&nbsp;</span></div>';continue;}
      var x=W(dl.weather_code[j]),lo=dl.temperature_2m_min[j],hi=dl.temperature_2m_max[j];
      html+='<div class="wxday">'+head+'<span class="ic" title="'+x[1]+'">'+x[0]+'</span>'+
        '<span class="tp">'+T(Math.round(lo)+'~'+C(hi),Math.round(lo*9/5+32)+'~'+F(hi))+'</span>'+
        '<span class="rain">'+T('비 ','Rain ')+P(dl.precipitation_probability_max[j])+'%</span></div>';
    }
    document.getElementById('wxDays').innerHTML=html;
    if(!html){document.getElementById('wxDays').hidden=true;}
    box.hidden=false;
  }).catch(function(){});
})();
"""

page = page.replace('</style>\n</head>', _wx_css + '</style>\n</head>', 1)
assert _wx_css in page
_nav = '<nav class="tabs" id="menu"'
assert page.count(_nav) == 1
page = page.replace(_nav, _wx_html + '\n' + _nav, 1)
page = page.replace('</body>', '<script>' + _wx_js + '</script>\n</body>', 1)
