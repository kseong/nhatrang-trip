# 구글 내 지도(My Maps)에 가져올 장소 목록 만들기: python3 maps/make_csv.py → maps/nhatrang-places.csv
# gen.py 의 place(...) 카드에서 이름·종류·설명을 뽑고, 리조트와 ATM 을 더한다. 카드를 고치면 다시 실행한다.
import ast, csv, os, re
here = os.path.dirname(os.path.abspath(__file__))
tree = ast.parse(open(os.path.join(here, '..', 'gen.py'), encoding='utf-8').read())
calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'place']
CAT = {'see': '구경·놀이', 'food': '식당', 'snack': '간식·카페', 'spa': '온천·스파', 'shop': '쇼핑'}

def val(n):
    try: return ast.literal_eval(n)
    except ValueError: return None
def clean(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s or '')).strip()

rows = [['미아 리조트 (우리 숙소)', 'Mia Resort Nha Trang', '숙소', 'Mia Resort Nha Trang', 'Mia Resort Nha Trang', '', '', '우리 숙소. 시내 가는 무료 셔틀은 10:00, 15:00, 20:30 에 출발해요.'],
        ['시내 셔틀 타고 내리는 곳', 'Quinter Central Nha Trang', '셔틀', 'City shuttle stop', 'Quinter Central (86/4 Trần Phú)', '', '무료',
         'Quinter Central 호텔 앞. 리조트로 돌아오는 차는 10:30, 15:30, 21:00 에 출발해요. 21:00 가 마지막 차예요.']]
for c in calls:
    a = [val(x) for x in c.args]
    k = {x.arg: val(x.value) for x in c.keywords}
    cat, tag, _, ko, en, desc = a[:6]
    q = k.get('q') or (a[7] if len(a) > 7 else None)
    if not q: print('위치 없음, 건너뜀:', ko); continue
    kind = tag.split(' · ')[0]
    ko_ = lambda x: clean(x[0]) if x else ''
    extra = k.get('extra') or (a[8] if len(a) > 8 else None)
    rows.append([ko if kind in ko else f'{ko} · {kind}', q, CAT[cat.split()[0]], en, clean(k.get('vn')),
                 ko_(k.get('menu')), ko_(k.get('price')), ' '.join(x for x in (clean(desc), ko_(extra)) if x)])
# ATM: updates.json 의 트래블월렛 메모(2026-12, 직접 확인은 안 함)
VP = '트래블월렛이면 현지 ATM 수수료가 없다고 해요. 1회 최대 500만 동. 화면에서 수수료 0 VND 인지 확인하세요. (받은 정보, 직접 확인은 안 함)'
TP = 'VPBank 다음 후보. 일부 기기는 해외 카드 수수료가 붙을 수 있으니 출금 직전 화면에서 수수료 0 VND 인지 확인하세요. (받은 정보, 직접 확인은 안 함)'
for bank, addr, area, note in [
    ('VPBank', '26 Yersin, Vạn Thạnh', '대성당·시내 중심에서 가까움', VP),
    ('VPBank', '160 Ngô Gia Tự, Phước Tiến', '시내 남쪽', VP),
    ('VPBank', '582 Lê Hồng Phong, Phước Long', '시내 남쪽, 빈펄 선착장 가는 길', VP),
    ('TPBank', '50 Lê Thánh Tôn', '호텔가·야시장 근처. 메모에는 9F 번지였지만 구글맵에는 50번지로 나와요', TP),  # 2026-12-24 구글맵 확인
    ('TPBank', '79 Yersin, Phương Sài', '대성당 근처', TP)]:
    rows.append([f'{bank} ATM ({addr.split(",")[0]})', f'{addr}, Nha Trang, Khánh Hòa, Vietnam', 'ATM', f'{bank} ATM', bank, '', '', f'{area}. {note}'])
rows.append(['ATM (골드코스트몰 1층)', '01 Trần Hưng Đạo, Nha Trang, Khánh Hòa, Vietnam', 'ATM', 'ATM, Gold Coast Mall 1F', '', '', '',
             '롯데마트와 같은 건물 1층 (쇼핑몰 홈페이지 기준). 어느 은행인지와 해외 카드 수수료는 확인하지 못했어요. 화면에서 수수료를 보고 결정하세요.'])
rows.append(['BIDV 은행 (11 Quang Trung)', '11 Quang Trung, Nha Trang, Khánh Hòa, Vietnam', 'ATM', 'BIDV Bank', 'BIDV', '', '',
             '롯데마트에서 걸어서 10분쯤. 창구는 보통 평일에만 열고 점심에 쉬어요.'])
assert len({r[0] for r in rows}) == len(rows)
with open(os.path.join(here, 'nhatrang-places.csv'), 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['Name', 'Location', 'Category', 'English', 'Local name', 'What to order', 'Price', 'Notes'])
    w.writerows(rows)
print(len(rows), '곳')
