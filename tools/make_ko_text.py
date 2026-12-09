# translation/ko/*.tsv + work/v3_rows.json -> translation/ko_text.txt
# 열: 파일 \t 번호(대사 순서+1) \t 화자 \t 본문 \t 검색용 \t 읽기용
import json, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = {
 '景次':'게이지','茱萸子':'구미코','リリ':'릴리','志乃':'시노','アルネ':'아르네','ユニィ':'유니','奏':'가나데',
 '志乃パパ':'시노 아빠','魚政':'우오마사','電気屋':'전파상','鉄次':'데쓰지','乾湯主人':'이누이탕 주인','ベル':'베르',
 '子分予備':'예비 부하','布団屋':'이불 가게','肉花':'니쿠하나','八百屋':'채소 가게','花屋':'꽃집','帽子屋':'모자 가게',
 'ころな':'코로나','犬':'개','子分達':'부하들','みんな':'모두','果物屋':'과일 가게','景次・茱萸子':'게이지・구미코',
 '斑馬町のみんな':'한마 마을 사람들','子分黒':'검은 부하','景次＆志乃＆茱萸子':'게이지&시노&구미코',
}
def name(n):
    if n is None: return ''
    if n in NAMES: return NAMES[n]
    m = re.fullmatch(r'(洗脳)?子分([Ａ-Ｚ])', n)
    if m:
        return ('세뇌된 ' if m.group(1) else '') + '부하' + chr(ord(m.group(2)) - 0xFEE0)
    raise KeyError(n)
rows = json.load(open(os.path.join(ROOT, 'work', 'v3_rows.json'), encoding='utf-8'))
out = []; scene = []
for scn, rs in rows.items():
    b = scn[:6]
    ko = dict(l.rstrip('\n').split('\t', 1) for l in open(os.path.join(ROOT, 'translation', 'ko', b + '.tsv'), encoding='utf-8') if l.strip())
    for i, r in enumerate(rs):
        t = ko[str(i)]
        plain = re.sub(r'%D\$vl\d+;', '', t)
        out.append('\t'.join([b + '.ks', str(i + 1), name(r['disp'] or r['spk']), t, plain, plain]))
        for x in (r['spk'] or '', r['jp'], r['en'] or ''): assert '\t' not in x and '\n' not in x
        scene.append('\t'.join([r['spk'] or '', r['jp'], r['en'] or '', name(r['disp'] or r['spk']), t, plain]))
open(os.path.join(ROOT, 'translation', 'ko_text.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
# 3편 엔진은 대사를 convertSceneText([화자, 표시이름, [[이름,본문] x3], ...])로 바꿈 -> 화자·일본어·영어로 찾음
# 칸: 화자, 일본어, 영어, 한국어 이름, 한국어 본문, 한국어 본문(%D 코드 뺀 것)
open(os.path.join(ROOT, 'translation', 'ko_scene.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(scene) + '\n')
print(len(out), len(scene))
