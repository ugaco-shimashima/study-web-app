# えきの かんじ れんしゅう（IRいしかわ鉄道）

IRいしかわ鉄道線（大聖寺〜倶利伽羅、19駅）の駅名標に、駅名の漢字を手書きで書きこんで練習する子ども向けアプリ。お手本と見比べて自分で ○ をつけます。

- `index.html` … アプリ本体
- `photos/` … IRいしかわ鉄道の電車の写真2枚（`norimono_sansu/photos` と同じもの）

公開版: https://ugaco-shimashima.github.io/study-web-app/eki_kanji/

## 写真について

Wikimedia Commons の自由ライセンスの写真です。アプリ内に撮影者名とライセンスを表示しています。

- ir1.jpg … Toshinori baba / CC BY-SA 4.0 / https://commons.wikimedia.org/wiki/File:IR_Ishikawa_Railway_521_tsubata_station.JPG
- ir2.jpg … Suikotei / CC BY 4.0 / https://commons.wikimedia.org/wiki/File:IR_Ishikawa_Kuha_520-43_at_Komaiko_Station.jpg

## メモ

- 正解・まちがいの記録はブラウザの localStorage（キー `eki-kanji-ir`）に保存されます。
- 駅の並び・よみ・ローマ字は `ST` の配列にあります（大聖寺 → 倶利伽羅の順）。
