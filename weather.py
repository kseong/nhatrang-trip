# 날씨 한 줄 (Open-Meteo, 키 없음). 바로가기 목록 바로 위. 누르면 여행 기간(12/23~30) 하루별 예보가 펼쳐진다.
# 위치는 리조트(깜란 바이다이) 근처. gen.py 끝에서 chat.py 다음에 실행된다.
_wx_html = ('<details class="wx" id="wx" hidden><summary id="wxNow"></summary>'
 '<div class="wxdays" id="wxDays"></div>'
 '<p class="wxsrc"><span class="ko" lang="ko">리조트 근처 예보 · Open-Meteo. 예보는 약 2주 앞까지 나와요.</span>'
 '<span class="en" lang="en">Forecast near the resort · Open-Meteo. Forecasts reach about two weeks ahead.</span></p></details>')

_wx_css = """.wx{margin:14px 0 0;border-radius:14px;background:var(--surface)}
.wx[hidden]{display:none}
.wx>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:8px;min-height:48px;padding:6px 14px;font-weight:600}
.wx>summary::-webkit-details-marker{display:none}
.wx>summary::after{content:"";margin-left:auto;flex:none;width:9px;height:9px;border-right:2px solid var(--accent);border-bottom:2px solid var(--accent);transform:rotate(45deg);margin-bottom:4px}
.wx[open]>summary::after{transform:rotate(-135deg);margin-bottom:-4px}
.wx .muted2{color:var(--muted);font-weight:400}
.wxdays{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;padding:0 10px 4px}
.wxday{text-align:center;padding:8px 2px;border-radius:10px;background:var(--bg);font-size:.88rem;line-height:1.35}
.wxday b{display:block;font-size:.85rem}
.wxday .ic{font-size:1.3rem;display:block}
.wxday .rain{color:var(--plan)}
.wxday.none{color:var(--muted)}
.wxsrc{margin:6px 14px 10px;font-size:.78rem;color:var(--muted)}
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
  var KD=['일','월','화','수','목','금','토'],ED=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  fetch(URL_).then(function(r){return r.json();}).then(function(d){
    var c=d.current,w=W(c.weather_code),dl=d.daily,i0=0;
    var today=dl.time[0];
    var rain=dl.precipitation_probability_max[0];
    document.getElementById('wxNow').innerHTML='<span aria-hidden="true">'+w[0]+'</span>'+
      T('나트랑 지금 '+Math.round(c.temperature_2m)+'° '+w[1],'Nha Trang now '+Math.round(c.temperature_2m)+'° '+w[2])+
      ' <span class="muted2">'+T('· 오늘 비 '+(rain==null?'-':rain)+'%','· rain today '+(rain==null?'-':rain)+'%')+'</span>';
    var html='';
    for(var day=23;day<=30;day++){
      var key='2026-12-'+day,j=dl.time.indexOf(key),dt=new Date(key+'T00:00:00'),wd=dt.getDay();
      var head='<b>'+T('12/'+day+' '+KD[wd],'Dec '+day+' '+ED[wd])+'</b>';
      if(j<0||dl.weather_code[j]==null){html+='<div class="wxday none">'+head+'<span class="ic">·</span>'+T('아직','Not yet')+'</div>';continue;}
      var x=W(dl.weather_code[j]);
      html+='<div class="wxday">'+head+'<span class="ic" title="'+x[1]+'">'+x[0]+'</span>'+
        Math.round(dl.temperature_2m_min[j])+'~'+Math.round(dl.temperature_2m_max[j])+'°'+
        '<br><span class="rain">'+T('비 ','rain ')+(dl.precipitation_probability_max[j]==null?'-':dl.precipitation_probability_max[j])+'%</span></div>';
    }
    document.getElementById('wxDays').innerHTML=html;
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
