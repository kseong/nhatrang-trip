# 물어보기 챗봇 화면 (Deep Chat 패키지 사용). gen.py 끝에서 post.py 다음에 실행된다.
# 서버가 아직 없어서 CHAT_URL 이 비어 있으면 "준비 중" 답만 한다.
# 서버 전까지는 주소에 ?chat 을 붙여야 버튼이 보인다 (가족에게는 안 보임).
CHAT_URL = "https://nhatrang-ask.kiae-seong.workers.dev"
CHAT_LIVE = True  # 서버 배포가 끝나면 True: ?chat 없이도 버튼이 보인다
DEEPCHAT = "https://cdn.jsdelivr.net/npm/deep-chat@2.5.1/dist/deepChat.bundle.js"

_ask_btn = ('<button class="askbtn" id="askBtn" type="button" hidden aria-haspopup="dialog">'
 '<span aria-hidden="true">💬</span><span class="ko" lang="ko">Ki-AI에게 물어보기</span><span class="en" lang="en">Ask Ki-AI</span></button>')
_ask_fab = ('<button class="askbtn askfab" id="askFab" type="button" hidden aria-haspopup="dialog">'
 '<span aria-hidden="true">💬</span><span class="ko" lang="ko">Ki-AI에게 묻기</span><span class="en" lang="en">Ask Ki-AI</span></button>')
_chat_html = (_ask_fab + '<div class="askpanel" id="askPanel" hidden role="dialog" aria-modal="true" aria-labelledby="askTitle">'
 '<div class="askhead"><h2 id="askTitle"><span aria-hidden="true">💬</span> <span class="ko" lang="ko">Ki-AI</span><span class="en" lang="en">Ki-AI</span></h2>'
 '<button class="askclose" id="askClose" type="button"><span class="ko" lang="ko">✕ 닫기</span><span class="en" lang="en">✕ Close</span></button></div>'
 '<p class="asknote"><span class="ko" lang="ko">이 페이지 내용으로만 답해요. 질문과 답은 기애가 보고 페이지를 보완해요. 중요한 것은 안내에서 한 번 더 확인해 주세요.</span>'
 '<span class="en" lang="en">Answers come from this page only. Kiae reads the questions and answers to improve the page. Check anything important in the guide.</span></p>'
 '<div class="askbody" id="askBody"></div></div>')

_chat_css = """.askbtn{margin-top:12px;min-height:48px;padding:0 16px;display:inline-flex;align-items:center;gap:6px;border:0;border-radius:999px;background:var(--ai);color:var(--on-ai);font:600 .95rem var(--body);cursor:pointer;white-space:nowrap}
.askfab{position:fixed;right:14px;bottom:78px;z-index:6;margin:0;box-shadow:0 4px 14px rgba(0,0,0,.2)}
.askfab[hidden]{display:none}
.askbtn[hidden],.askpanel[hidden]{display:none}
.askpanel{position:fixed;inset:0;z-index:20;display:flex;flex-direction:column;max-width:580px;margin:0 auto;height:100vh;height:100dvh;background:var(--bg)}
@media (min-width:600px){.askpanel{box-shadow:0 0 0 100vmax rgba(0,0,0,.4)}}
.askhead{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 12px 6px 16px}
.askhead h2{margin:0;font-size:1.15rem}
.askclose{min-height:48px;padding:0 16px;border:0;border-radius:999px;background:var(--surface);color:var(--accent);font:600 .95rem var(--body);cursor:pointer}
.asknote{margin:0 16px 8px;font-size:.82rem;color:var(--muted);line-height:1.5}
.askbody{flex:1;min-height:0;border-top:1px solid var(--line);padding-bottom:calc(24px + env(safe-area-inset-bottom))}
.askbody deep-chat{display:block}
html.askopen,html.askopen body{overflow:hidden}
.askpanel.kb .asknote{display:none}
.askpanel.kb .askhead{padding:4px 8px 4px 16px}
.askpanel.kb .askhead h2{font-size:1rem}
.askpanel.kb .askclose{min-height:44px;padding:0 14px}
.askpanel.kb .askbody{padding-bottom:6px}
"""

_chat_js = """
(function(){
  var CHAT_URL=@URL@, SRC=@SRC@;
  var btn=document.getElementById('askBtn'),panel=document.getElementById('askPanel'),body=document.getElementById('askBody'),root=document.documentElement;
  var q=new URLSearchParams(location.search);
  if(@LIVE@||q.has('chat'))btn.hidden=false;
  var dc=null,dcLang=null;
  function en(){return root.classList.contains('en');}
  var TXT={
    ko:{hello:'안녕하세요, Ki-AI예요! 나트랑 여행에 대해 물어보세요.<br>예를 들면 이런 것들이요.',
        sug:['12월 25일에 뭐 해요?','리조트에서 시내까지 어떻게 가요?','고수 빼 달라는 말은 베트남어로 뭐예요?'],
        ph:'궁금한 것을 적어 주세요',wait:'아직 준비 중이에요. 곧 답할 수 있게 할게요.',err:'지금은 답을 못 가져왔어요. 잠시 뒤 다시 해 주세요.'},
    en:{hello:'Hi, I’m Ki-AI! Ask anything about the Nha Trang trip.<br>For example:',
        sug:['What are we doing on Dec 25?','How do we get from the resort to the city?','How do I say "no cilantro" in Vietnamese?'],
        ph:'Type your question',wait:'Not ready yet. Answers are coming soon.',err:"Couldn't get an answer just now. Please try again in a moment."}
  };
  function intro(T){
    return '<div class="hello">'+T.hello+'</div>'+T.sug.map(function(s){
      return '<button type="button" class="sug">'+s+'</button>';}).join('');
  }
  function build(){
    var L=en()?'en':'ko',T=TXT[L];
    if(dc&&dcLang===L)return;
    body.innerHTML='';
    dc=document.createElement('deep-chat');dcLang=L;
    dc.setAttribute('style','width:100%;height:100%;border:0;background:var(--bg);font-family:var(--body);font-size:var(--fs)');
    dc.introMessage={html:intro(T)};
    dc.remarkable={breaks:true,linkify:true};
    dc.textInput={placeholder:{text:T.ph,style:{color:'var(--muted)'}},
      styles:{container:{width:'calc(100% - 24px)',margin:'0',background:'var(--surface)',border:'1px solid var(--line)',borderRadius:'24px',boxShadow:'none'},
              text:{fontSize:'var(--fs)',color:'var(--ink)',padding:'12px 52px 12px 16px',lineHeight:'1.5'}}};
    dc.submitButtonStyles={submit:{container:{default:{width:'40px',height:'40px',bottom:'6px',right:'6px',borderRadius:'999px',backgroundColor:'var(--accent)',padding:'0'}},
        svg:{content:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="22" height="22"><path d="M12 3.5 4.5 11h5v9.5h5V11h5z"/></svg>',
             styles:{default:{width:'22px',height:'22px',filter:'none',color:'var(--on)',margin:'9px'}}}},
      loading:{container:{default:{backgroundColor:'var(--surface)'}}},
      stop:{container:{default:{backgroundColor:'var(--surface)'}}}};
    dc.messageStyles={default:{
        shared:{bubble:{fontSize:'var(--fs)',lineHeight:'1.6',padding:'10px 14px',borderRadius:'18px',maxWidth:'85%'},outerContainer:{marginTop:'6px'}},
        user:{bubble:{backgroundColor:'var(--accent)',color:'var(--on)'}},
        ai:{bubble:{backgroundColor:'var(--surface)',color:'var(--ink)'}}},
      intro:{bubble:{backgroundColor:'transparent',color:'var(--ink)',maxWidth:'100%',padding:'6px 4px'}},
      loading:{message:{styles:{bubble:{backgroundColor:'var(--surface)',color:'var(--accent)'}}}}};
    dc.auxiliaryStyle='.hello{margin-bottom:10px;line-height:1.6}'+
      '.sug{display:block!important;width:100%!important;min-height:48px;margin:8px 0 0!important;padding:10px 14px!important;text-align:left;border:0!important;border-radius:14px!important;background:var(--accent-soft)!important;color:var(--accent)!important;font:600 0.95em var(--body)!important;cursor:pointer}'+
      '.submit-button svg{display:block!important;width:22px!important;height:22px!important;margin:9px!important;color:var(--on);filter:none!important}.submit-button svg,.submit-button svg path{fill:var(--on)!important;stroke:none!important}'+
      '#messages{padding:8px 12px}#chat-view{background:var(--bg)}a{color:var(--accent)}';
    dc.errorMessages={displayServiceErrorMessages:false,overrides:{default:T.err}};
    if(CHAT_URL){
      dc.connect={url:CHAT_URL,method:'POST'};
    }else{
      dc.connect={handler:function(b,signals){setTimeout(function(){signals.onResponse({text:T.wait});},500);}};
    }
    dc.addEventListener('click',function(e){
      var b=e.composedPath().find(function(n){return n.classList&&n.classList.contains('sug');});
      if(b)return dc.submitUserMessage({text:b.textContent});
      var l=e.composedPath().find(function(n){return n.tagName==='A'&&n.href;});
      if(!l)return;
      e.preventDefault();
      var u=new URL(l.href,location.href);
      if(u.origin===location.origin&&u.pathname===location.pathname&&u.hash){open(false);location.hash=u.hash;}
      else window.open(u.href,'_blank','noopener');
    });
    body.appendChild(dc);
  }
  var loaded=false;
  function load(cb){if(loaded)return cb();var s=document.createElement('script');s.type='module';s.src=SRC;
    s.onload=function(){loaded=true;cb();};document.head.appendChild(s);}
  function open(on){
    panel.hidden=!on;root.classList.toggle('askopen',on);btn.setAttribute('aria-expanded',on?'true':'false');
    if(on)load(function(){build();setTimeout(function(){try{dc.focusInput&&dc.focusInput();}catch(e){}},300);});
    else btn.focus();
  }
  btn.addEventListener('click',function(){open(true);});
  var fab=document.getElementById('askFab');
  fab.addEventListener('click',function(){open(true);});
  // 위쪽 버튼이 화면에서 사라지면 오른쪽 아래(목차 위)에 떠 있는 버튼을 보인다
  if(!btn.hidden&&'IntersectionObserver' in window){
    new IntersectionObserver(function(es){fab.hidden=es[0].isIntersecting;}).observe(btn);
  }
  // 폰 키보드가 열리면 안내 문장을 숨기고 제목 줄을 얇게 (대화가 보이는 칸을 넓게)
  var vv=window.visualViewport;
  if(vv){var kb=function(){panel.classList.toggle('kb',!panel.hidden&&vv.height<window.innerHeight-120);};
    vv.addEventListener('resize',kb);window.addEventListener('resize',kb);}
  document.getElementById('askClose').addEventListener('click',function(){open(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!panel.hidden)open(false);});
})();
""".replace("@URL@", repr(CHAT_URL)).replace("@LIVE@", "true" if CHAT_LIVE else "false").replace("@SRC@", repr(DEEPCHAT))

# 1) 페이지 본문(한국어)을 글자만 뽑아 worker/knowledge.txt 로 저장 (챗봇 서버가 아는 내용, gitignore)
import html.parser as _hp
_BASE = "https://kseong.github.io/nhatrang-trip/"
class _Text(_hp.HTMLParser):
    # 글자만 뽑되, 챗봇이 링크를 알려 줄 수 있게 칸·카드·지도 주소를 [링크: ...] 로 남긴다
    BLOCK = {"p", "li", "h1", "h2", "h3", "div", "section", "dt", "dd", "br", "tr", "summary", "details", "header", "label", "ul", "ol", "dl", "table"}
    VOID = {"br", "img", "input", "meta", "link", "hr", "source", "wbr"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []; self.stack = []; self.skip = 0; self.card = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        hide = tag in ("script", "style", "svg", "button", "nav") or "en" in cls or "totop" in cls or "hidden" in a or a.get("aria-hidden") == "true"
        if tag in self.BLOCK: self.out.append("\n")
        if tag == "h2": self.out.append("\n## ")
        if tag == "h3": self.out.append("### ")
        if tag == "li": self.out.append("- ")
        if tag == "article" and (a.get("id") or "").startswith("p-"): self.card = a["id"]
        if tag in self.VOID: return
        suf = ""
        href = a.get("href") or ""
        if tag == "h2" and a.get("id"): suf = f" [링크: {_BASE}#{a['id']}]"
        elif tag == "h3" and self.card: suf = f" [링크: {_BASE}#{self.card}]"; self.card = None
        elif tag == "a" and href.startswith("http"): suf = f" [링크: {href}]"
        elif tag == "a" and href.startswith("#") and len(href) > 1: suf = f" [링크: {_BASE}{href}]"
        self.stack.append((hide, suf))
        if hide: self.skip += 1
    def handle_endtag(self, tag):
        if tag in self.VOID: return
        if self.stack:
            hide, suf = self.stack.pop()
            if hide: self.skip -= 1
            elif suf and not self.skip: self.out.append(suf)
        if tag in self.BLOCK: self.out.append("\n")
    def handle_data(self, d):
        if not self.skip: self.out.append(d)

def _knowledge(src):
    i = src.index("<header class=\"top\">"); j = src.index("</main>")
    p = _Text(); p.feed(src[i:j])
    lines = [" ".join(l.split()) for l in "".join(p.out).split("\n")]
    text = "\n".join(l for l in lines if l and l not in ("-", "##", "###"))
    return text.replace("\n## ", "\n\n## ")

_kn = _knowledge(page) + globals().get('_news_kn', '')
assert len(_kn) > 3000, len(_kn)
_os.makedirs(_os.path.join(_here, "worker"), exist_ok=True)
open(_os.path.join(_here, "worker", "knowledge.txt"), "w", encoding="utf-8").write(_kn + "\n")

page = page.replace('</style>\n</head>', _chat_css + '</style>\n</head>', 1)
assert _chat_css in page
_lead = re.search(r'<p class="muted lead">.*?</p>', page).group(0)
assert page.count(_lead) == 1
page = page.replace(_lead, _lead + _ask_btn)
page = page.replace('</body>', _chat_html + '<script>' + _chat_js + '</script>\n</body>', 1)
assert 'id="askPanel"' in page
