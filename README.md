# おべんきょう アプリ

子ども向けの学習Webアプリ集。GitHub Pages で公開しています。

- `norimono_sansu/` … のりもの さんすう（電車とバスで たしざん・ひきざん）
- `eki_kanji/` … えきの かんじ れんしゅう（IRいしかわ鉄道の駅名）
- `index.html` … 2つのアプリへの入り口

## iPad で使うとき

それぞれのアプリを Safari で開き、共有ボタン →「ホーム画面に追加」から使うと、スタンプなどの記録が消えにくくなります。
記録はその端末の中（localStorage）に保存されます。Safari の「履歴とWebサイトデータを消去」やホーム画面のアイコン削除で消えます。

## 写真

写真は Wikimedia Commons の自由ライセンスのものです。撮影者名とライセンスは各アプリ内と `norimono_sansu/photos/meta.json`、`eki_kanji/README.md` に載せています。

## フォント

フォント（M PLUS Rounded 1c、Zen Maru Gothic、Klee One）は、アプリで使う文字だけを含む形で各アプリの `fonts/` に置いています（外部への読み込みをなくすため）。
ライセンスは SIL Open Font License で、本文は各 `fonts/OFL.txt` にあります。
アプリの文章を変えて新しい文字が増えたら、`python tools/make_fonts.py` を実行して作り直してください。
