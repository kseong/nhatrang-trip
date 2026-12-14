# 새 소식 (updates.json). 날씨 바로 아래, 바로가기 위. 최근 3개가 보이고 "더 보기"로 10개까지.
# 그보다 오래된 소식은 페이지에는 없고 챗봇 지식(_news_kn)에만 들어간다.
# updates.json 은 Kiae 가 챗에 비밀 단어와 함께 쓰면 챗봇 서버(worker)가 GitHub 에 바로 고쳐 넣는다. 최신이 맨 앞.
import json as _json, html as _html
_news_all = _json.load(open(_os.path.join(_here, 'updates.json'), encoding='utf-8'))
# show:false 는 "메모" (페이지에 안 보이고 챗봇만 안다)
_news = [n for n in _news_all if n.get('show', True)]
_SHOW, _MAX = 3, 10

def _nd(d):
    m, dd = d[5:7], d[8:10]
    return f"{int(m)}/{int(dd)}"

def _nli(n):
    return (f'<li><span class="nd">{_nd(n["date"])}</span>'
            f'<span class="nt">{t(_html.escape(n["ko"]), _html.escape(n.get("en") or n["ko"]))}</span></li>')

_news_kn = ""
if _news:
    _top, _more = _news[:_SHOW], _news[_SHOW:_MAX]
    _h = ('<section class="news" id="news" aria-label="새 소식 News">'
          f'<h2 class="newsh"><span aria-hidden="true">📢</span> {t("새 소식", "News")}</h2>'
          '<ul class="newsl">' + ''.join(_nli(n) for n in _top) + '</ul>')
    if _more:
        _h += ('<details class="newsmore"><summary>' + t(f"더 보기 ({len(_more)})", f"More ({len(_more)})") + '</summary>'
               '<ul class="newsl">' + ''.join(_nli(n) for n in _more) + '</ul></details>')
    _h += ('<button type="button" class="newsask" id="newsAsk" hidden>'
           + t("💬 자세한 건 Ki-AI에게 물어보세요", "💬 Ask Ki-AI for details") + ' ›</button></section>')
    _css = """.news{margin:12px max(16px,calc((100% - 548px) / 2)) 0;padding:14px 16px 10px;border-radius:16px;background:var(--surface)}
.newsh{margin:0 0 8px;font-size:1.05rem;font-weight:700}
.newsl{list-style:none;margin:0;padding:0}
.newsl li{display:flex;gap:10px;padding:8px 0;border-top:1px solid var(--line);line-height:1.45}
.newsl li:first-child{border-top:0}
.newsl .nd{flex:none;min-width:2.6em;font-weight:700;color:var(--accent)}
.newsmore>summary{list-style:none;cursor:pointer;min-height:44px;display:flex;align-items:center;gap:6px;font-weight:600;color:var(--accent)}
.newsmore>summary::-webkit-details-marker{display:none}
.newsmore>summary::after{content:"";width:8px;height:8px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);margin:-4px 0 0 4px}
.newsmore[open]>summary::after{transform:rotate(-135deg);margin:4px 0 0 4px}
.newsmore[open]>summary{border-bottom:1px solid var(--line)}
.newsask{display:block;width:100%;min-height:44px;margin:6px 0 0;padding:8px 0;border:0;border-top:1px solid var(--line);background:none;color:var(--ai);font:600 .92rem var(--body);text-align:left;cursor:pointer}
.newsask[hidden]{display:none}
"""
    _js = """(function(){var a=document.getElementById('newsAsk'),b=document.getElementById('askBtn');
if(!a||!b)return;function s(){a.hidden=b.hidden;}s();new MutationObserver(s).observe(b,{attributes:true,attributeFilter:['hidden']});
a.addEventListener('click',function(){b.click();});})();"""
    page = page.replace('</style>\n</head>', _css + '</style>\n</head>', 1)
    _nav = '<nav class="tabs" id="menu"'
    assert page.count(_nav) == 1
    page = page.replace(_nav, _h + '\n' + _nav, 1)
    page = page.replace('</body>', '<script>' + _js + '</script>\n</body>', 1)


if _news_all:
    _news_kn = "\n\n[새 소식과 기애 메모 전체 (최신이 위, 기애가 올림. 페이지의 다른 내용과 다르면 이것을 따른다)]\n" + "\n".join(
        f'- {n["date"]}: ' + (n.get("detail") or n.get("ko", "")) for n in _news_all)
