"""アプリで使う文字だけを含むフォントを Google Fonts から取ってきて、各アプリの fonts/ に置く。

アプリの文章を変えて新しい文字が増えたら、もう一度実行する:
    python tools/make_fonts.py

フォントは SIL Open Font License（OFL）です。ライセンス文も fonts/ に一緒に置きます。
"""
import os, re, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'

FAMILIES = {  # 表示名: (ファイル名の頭, OFL のフォルダ名)
    'M PLUS Rounded 1c': ('mplusrounded1c', 'mplusrounded1c'),
    'Zen Maru Gothic': ('zenmarugothic', 'zenmarugothic'),
    'Klee One': ('kleeone', 'kleeone'),
}
APPS = {  # アプリのフォルダ: (文字を集めるファイル, 使うフォントと太さ)
    'norimono_sansu': (['norimono_sansu/index.html', 'index.html'],
                       {'M PLUS Rounded 1c': [500, 800], 'Zen Maru Gothic': [500, 700]}),
    'eki_kanji': (['eki_kanji/index.html'],
                  {'M PLUS Rounded 1c': [500, 800], 'Zen Maru Gothic': [500, 700], 'Klee One': [600]}),
}
# ページの中で あとから組み立てる文字（数字・かな など）も入れておく
EXTRA = ''.join(chr(c) for c in range(0x20, 0x7f))
EXTRA += ''.join(chr(c) for c in range(0x3041, 0x3097)) + ''.join(chr(c) for c in range(0x30a1, 0x30fb))
EXTRA += 'ー〜・、。「」『』（）！？＋－＝×÷→←↑↓○◯✕…：／％０１２３４５６７８９'


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


# google/fonts に OFL.txt が無いフォントは、METADATA の著作権表示と OFL 本文から作る
COPYRIGHT = {'mplusrounded1c': 'Copyright 2016 The Rounded M+ Project Authors.'}


def ofl_text(ofl):
    if ofl not in COPYRIGHT:
        return get(f'https://raw.githubusercontent.com/google/fonts/main/ofl/{ofl}/OFL.txt').decode('utf-8')
    base = get('https://raw.githubusercontent.com/google/fonts/main/ofl/kleeone/OFL.txt').decode('utf-8')
    body = base[base.index('This Font Software is licensed'):]
    return COPYRIGHT[ofl] + '\n\n' + body


def chars_of(files):
    s = set(EXTRA)
    for f in files:
        s |= set(open(os.path.join(ROOT, f), encoding='utf-8').read())
    return ''.join(sorted(c for c in s if c.isprintable() and c not in '\r\n\t'))


def main():
    licenses = {}
    for app, (files, fams) in APPS.items():
        out = os.path.join(ROOT, app, 'fonts')
        os.makedirs(out, exist_ok=True)
        text = chars_of(files)
        css = ['/* tools/make_fonts.py で作成。フォントは SIL Open Font License（OFL.txt をみてください）*/']
        for fam, weights in fams.items():
            slug, ofl = FAMILIES[fam]
            for w in weights:
                q = urllib.parse.urlencode({'family': f'{fam}:wght@{w}', 'text': text, 'display': 'swap'})
                sheet = get('https://fonts.googleapis.com/css2?' + q).decode('utf-8')
                m = re.search(r"url\((https://[^)]+)\)\s*format\('([^']+)'\)", sheet)
                if not m:
                    sys.exit(f'フォントの URL が見つかりません: {fam} {w}\n{sheet[:300]}')
                name = f'{slug}-{w}.woff2'
                data = get(m.group(1))
                open(os.path.join(out, name), 'wb').write(data)
                css.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url({name}) format('{m.group(2)}')}}")
                print(f'{app}/fonts/{name}  {len(data)//1024} KB')
            if ofl not in licenses:
                licenses[ofl] = ofl_text(ofl)
        open(os.path.join(out, 'fonts.css'), 'w', encoding='utf-8').write('\n'.join(css) + '\n')
        lic = []
        for fam in fams:
            ofl = FAMILIES[fam][1]
            lic.append(f'===== {fam} =====\n\n{licenses[ofl].strip()}\n')
        open(os.path.join(out, 'OFL.txt'), 'w', encoding='utf-8').write('\n'.join(lic))
        print(f'{app}: {len(text)} 文字')


if __name__ == '__main__':
    main()
