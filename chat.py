# "물어보기" AI 챗봇: gen.py 끝에서 post.py 다음에 실행된다.
# 1) 페이지 본문(한국어)을 글자만 뽑아 worker/knowledge.txt 로 저장 (챗봇이 아는 내용, 공개 사이트에는 올라가지 않음)
# 2) 페이지에 떠 있는 "💬 물어보기" 버튼과 대화창을 넣는다
import html.parser as _hp, json as _json

# Cloudflare Worker 주소. 비어 있으면 대화창에 "준비 중"이라고 나온다.
ASK_URL = _os.environ.get("NT_ASK_URL", "")
# 페이지에 대화창을 넣을지. Kiae 가 "아직 배포하지 말자" (2026-12-12) → 꺼 둠. 켤 때 True.
SHOW_ASK = _os.environ.get("NT_SHOW_ASK") == "1"

class _Text(_hp.HTMLParser):
    BLOCK = {"p", "li", "h1", "h2", "h3", "div", "section", "dt", "dd", "br", "tr", "summary", "details", "header", "label", "ul", "ol", "dl", "table"}
    VOID = {"br", "img", "input", "meta", "link", "hr", "source", "wbr"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []; self.stack = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        hide = tag in ("script", "style", "svg", "button", "nav") or "en" in cls or "totop" in cls or "hidden" in a or a.get("aria-hidden") == "true"
        if tag in self.BLOCK: self.out.append("\n")
        if tag == "h2": self.out.append("\n## ")
        if tag == "h3": self.out.append("### ")
        if tag == "li": self.out.append("- ")
        if tag in self.VOID: return
        self.stack.append(hide)
        if hide: self.skip += 1
    def handle_endtag(self, tag):
        if tag in self.VOID: return
        if self.stack and self.stack.pop(): self.skip -= 1
        if tag in self.BLOCK: self.out.append("\n")
    def handle_data(self, d):
        if not self.skip: self.out.append(d)

def _knowledge(src):
    i = src.index("<header class=\"top\">"); j = src.index("</main>")
    p = _Text(); p.feed(src[i:j])
    lines = [" ".join(l.split()) for l in "".join(p.out).split("\n")]
    text = "\n".join(l for l in lines if l and l not in ("-", "##", "###"))
    return text.replace("\n## ", "\n\n## ")

_kn = _knowledge(page)
assert len(_kn) > 3000, len(_kn)
_os.makedirs(_os.path.join(_here, "worker"), exist_ok=True)
open(_os.path.join(_here, "worker", "knowledge.txt"), "w", encoding="utf-8").write(_kn + "\n")

_ui = '''<a class="askbtn" id="askBtn" href="#ask" aria-expanded="false"><span class="ko" lang="ko">💬 물어보기</span><span class="en" lang="en">💬 Ask</span></a>
<div class="askshade" id="askShade" hidden></div>
<div class="ask" id="ask" hidden role="dialog" aria-modal="true" aria-labelledby="askTitle">
  <div class="askhead">
    <h2 id="askTitle"><span class="ko" lang="ko">💬 여행 도우미에게 물어보기</span><span class="en" lang="en">💬 Ask the trip helper</span></h2>
    <button type="button" class="askx" id="askClose"><span class="ko" lang="ko">✕ 닫기</span><span class="en" lang="en">✕ Close</span></button>
  </div>
  <div class="asklog" id="askLog" aria-live="polite">
    <p class="askmsg bot"><span class="ko" lang="ko">이 페이지에 적힌 여행 내용을 바탕으로 답해요. 페이지에 없는 내용은 모를 수 있어요.</span><span class="en" lang="en">I answer from what is written on this page. I may not know things that are not on it.</span></p>
  </div>
  <div class="askchips" id="askChips">
    <button type="button" data-q-ko="오늘 뭐해?" data-q-en="What are we doing today?"><span class="ko" lang="ko">오늘 뭐해?</span><span class="en" lang="en">What's on today?</span></button>
    <button type="button" data-q-ko="29일에 뭐해?" data-q-en="What are we doing on the 29th?"><span class="ko" lang="ko">29일에 뭐해?</span><span class="en" lang="en">Plans on the 29th?</span></button>
    <button type="button" data-q-ko="공항 픽업 예약됐어?" data-q-en="Is the airport pickup booked?"><span class="ko" lang="ko">공항 픽업 예약됐어?</span><span class="en" lang="en">Airport pickup booked?</span></button>
  </div>
  <form class="askcode" id="askCodeForm" hidden>
    <label for="askCode"><span class="ko" lang="ko">처음 한 번만, 기애에게 받은 가족 암호를 넣어 주세요.</span><span class="en" lang="en">First time only: enter the family code from Kiae.</span></label>
    <div class="askrow"><input id="askCode" autocomplete="off" autocapitalize="off" spellcheck="false"><button type="submit" class="btn"><span class="ko" lang="ko">확인</span><span class="en" lang="en">OK</span></button></div>
  </form>
  <form class="askrow" id="askForm">
    <textarea id="askInput" rows="1" maxlength="500" aria-label="질문 Question" placeholder="궁금한 것을 적어 주세요 · Ask here"></textarea>
    <button type="submit" class="btn" id="askSend"><span class="ko" lang="ko">보내기</span><span class="en" lang="en">Send</span></button>
  </form>
</div>
'''

_css = """.askbtn{position:fixed;left:14px;bottom:18px;z-index:6;min-height:48px;padding:0 16px;display:inline-flex;align-items:center;border-radius:999px;background:var(--bg);color:var(--accent);border:2px solid var(--accent);font-weight:600;font-size:.95rem;text-decoration:none;box-shadow:0 4px 14px rgba(11,110,138,.2)}
.askshade{position:fixed;inset:0;background:rgba(0,0,0,.4);z-index:10}
.ask{position:fixed;left:0;right:0;bottom:0;z-index:11;max-width:580px;margin:0 auto;height:88vh;height:88dvh;display:flex;flex-direction:column;gap:10px;background:var(--bg);border-radius:18px 18px 0 0;padding:14px 16px calc(14px + env(safe-area-inset-bottom));box-shadow:0 -6px 24px rgba(0,0,0,.25)}
.ask[hidden],.askshade[hidden],.askcode[hidden],.askchips[hidden]{display:none}
.askhead{display:flex;align-items:center;justify-content:space-between;gap:8px}
.askhead h2{font-size:1.1rem;margin:0}
.askx{min-height:44px;padding:0 14px;border:0;border-radius:999px;background:var(--surface);color:var(--muted);font:600 .92rem var(--body);cursor:pointer}
.asklog{flex:1;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding:4px 0}
.askmsg{max-width:88%;padding:10px 14px;border-radius:16px;white-space:pre-wrap;line-height:1.6}
.askmsg.bot{align-self:flex-start;background:var(--surface);border-bottom-left-radius:4px}
.askmsg.me{align-self:flex-end;background:var(--accent);color:var(--on);border-bottom-right-radius:4px}
.askmsg.wait{color:var(--muted)}
.askchips{display:flex;flex-wrap:wrap;gap:8px}
.askchips button{min-height:44px;padding:0 14px;border:0;border-radius:999px;background:var(--accent-soft);color:var(--accent);font:600 .9rem var(--body);cursor:pointer}
.askrow{display:flex;gap:8px;align-items:flex-end}
.askrow textarea,.askrow input{flex:1;min-width:0;min-height:48px;max-height:30vh;padding:12px 14px;border:1px solid var(--line);border-radius:14px;background:var(--surface);color:var(--ink);font:1rem var(--body);resize:none}
.askcode{display:flex;flex-direction:column;gap:8px;font-size:.92rem;color:var(--muted)}
"""

_js = """<script>
(function(){
  var URL=%s;
  var root=document.documentElement,btn=document.getElementById('askBtn'),box=document.getElementById('ask'),shade=document.getElementById('askShade');
  var log=document.getElementById('askLog'),form=document.getElementById('askForm'),input=document.getElementById('askInput'),send=document.getElementById('askSend');
  var codeForm=document.getElementById('askCodeForm'),codeIn=document.getElementById('askCode'),chips=document.getElementById('askChips');
  var history=[],busy=false,pending=null;
  function en(){return root.classList.contains('en');}
  function L(ko,e){return en()?e:ko;}
  function get(k){try{return localStorage.getItem(k);}catch(e){return null;}}
  function set(k,v){try{if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v);}catch(e){}}
  function open(o){box.hidden=!o;shade.hidden=!o;btn.setAttribute('aria-expanded',o?'true':'false');document.body.style.overflow=o?'hidden':'';
    if(o){if(!get('nt-ask-code'))askCode();else setTimeout(function(){input.focus();},50);}}
  function add(cls,text){var p=document.createElement('p');p.className='askmsg '+cls;p.textContent=text;log.appendChild(p);log.scrollTop=log.scrollHeight;return p;}
  function askCode(){codeForm.hidden=false;form.hidden=true;setTimeout(function(){codeIn.focus();},50);}
  btn.addEventListener('click',function(e){e.preventDefault();open(box.hidden);});
  document.getElementById('askClose').addEventListener('click',function(){open(false);});
  shade.addEventListener('click',function(){open(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!box.hidden)open(false);});
  codeForm.addEventListener('submit',function(e){e.preventDefault();var c=codeIn.value.trim();if(!c)return;set('nt-ask-code',c);codeForm.hidden=true;form.hidden=false;
    if(pending){var q=pending;pending=null;ask(q);}else input.focus();});
  chips.addEventListener('click',function(e){var b=e.target.closest('button');if(b)ask(b.getAttribute(en()?'data-q-en':'data-q-ko'));});
  form.addEventListener('submit',function(e){e.preventDefault();ask(input.value);});
  input.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();ask(input.value);}});
  input.addEventListener('input',function(){input.style.height='auto';input.style.height=Math.min(input.scrollHeight,window.innerHeight*.3)+'px';});
  function ask(q){
    q=(q||'').trim();if(!q||busy)return;
    if(!get('nt-ask-code')){pending=q;askCode();return;}
    input.value='';input.style.height='auto';chips.hidden=true;
    add('me',q);
    if(!URL){add('bot',L('아직 준비 중이에요. 곧 열릴 거예요!','Not ready yet. Coming soon!'));return;}
    busy=true;send.disabled=true;
    var w=add('bot wait',L('생각하는 중…','Thinking…'));
    var msgs=history.concat([{role:'user',content:q}]);
    fetch(URL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({code:get('nt-ask-code'),messages:msgs})})
      .then(function(r){return r.json().then(function(j){return {s:r.status,j:j};},function(){return {s:r.status,j:{}};});})
      .then(function(x){
        w.remove();
        if(x.s===401){set('nt-ask-code',null);log.lastChild.remove();add('bot',L('가족 암호가 맞지 않아요. 다시 넣어 주세요.','That family code did not work. Please enter it again.'));pending=q;askCode();return;}
        if(x.j&&x.j.answer){history=msgs.concat([{role:'assistant',content:x.j.answer}]).slice(-12);add('bot',x.j.answer);return;}
        add('bot',L('지금은 답을 가져오지 못했어요. 잠시 뒤에 다시 물어봐 주세요.','Could not get an answer right now. Please try again in a moment.'));
      })
      .catch(function(){w.remove();add('bot',L('인터넷 연결을 확인하고 다시 물어봐 주세요.','Please check the internet connection and try again.'));})
      .then(function(){busy=false;send.disabled=false;});
  }
})();
</script>
""" % _json.dumps(ASK_URL)

if SHOW_ASK:
    assert page.count('<main>') == 1 and page.count('</body>') == 1
    page = page.replace('</style>\n</head>', _css + '</style>\n</head>', 1)
    page = page.replace('</body>', _ui + _js + '</body>', 1)
    assert 'id="askBtn"' in page and _css in page
