# 資料5「狙い撃ち」

参照: [01_05_狙い撃ち（全48枚）](https://docs.google.com/presentation/d/1SoLhJfiacDsA19ee3Fe5Uf3PkgtIgptGp5QGgDpsXFA/edit)

## 操作

Level1でプレイを開始し、SPACEで発射します。パドルの左右への当て分けで、ボールを狙った方向へ反射させられます。全ブロックを壊してSPACEを押すと次のレベルへ進み、ゲームオーバー後のSPACEでは現在のレベルを最初から再開します。

## 資料5の実装

- `Paddle.GetTopNormal(HitLocation, Normal)`は`IsHitTopSurface`と`OutNormal`を返します。天面以外では元の法線を返します。
- 当たった位置のY座標をパドルの中心と半幅から-1〜1に変換し、`maxTiltNormalDeg`を掛けて法線をRoll方向へ回転させます。最大傾斜の初期値は資料指定の20度です。
- `Ball.ClampDirection`は実際のBlueprintマクロです。`Atan2(Degrees)`へY、Zの順に渡し、角度を`-90 + MinHorizontalAngleDeg`〜`90 - MinHorizontalAngleDeg`へ制限します。SinをY、CosをZに戻して出力します。
- `MinHorizontalAngleDeg`の初期値は15度です。パドルの最大傾斜と同様に詳細パネルで調整できます。
- `Paddle.Cube`のComponent Tagsに`Player`を追加しました。BallのHitでコンポーネントのタグ確認、Paddleへのキャスト、天面判定を行い、天面だけに法線補正と角度制限を適用します。側面・壁・ブロックは通常の法線で反射します。
- 通常反射と天面反射の両方で衝突音を再生します。
- `DrawDebugArrow`と`DrawDebugTopSurfaceNormals`を作成しました。長さ200、青色、先端100、太さ10の矢印を天面に21本描画できます。資料の最後の指示に合わせ、通常プレイのTickには接続していません。
- パドル半幅が0になった際の除算を保護し、範囲外の接触位置でも最大傾斜を超えないようにしています。

## 資料4の前提

作業開始時の01_05ブランチは資料3までの状態だったため、前回依頼分の資料4も反映しています。ブロックのHP・文字と色の更新・クリア表示・Level2・残球数の引き継ぎ・ループBGMを含みます。

Level1は15個、Level2は10個のブロックです。クリア後はLevel1 → Level2 → Level1と循環します。WAV原本は`SourceAssets/Audio`、音源の再生成コードは`Tools/generate_breakout_audio.py`にあります。

## 検証

Unreal Engine 5.8.4のPIEで以下を確認しています。

- 左端・中央・右端、半分の位置、範囲外の位置の法線。
- 最大傾斜0度・20度・60度での変化。
- 最低水平角0度・15度・30度と、入力角度-179〜179度の27組のマクロ出力。
- 実衝突での左右80%・中央の反射、および浅い入射からの上向きの脱出。
- パドル側面・壁で角度制限が適用されず通常反射となること。
- デバッグ矢印の関数の実行。
- 下枠への衝突でボール削除、3回のミスでゲームオーバー、再開時に3球へ復元。
- 最終アセットの実際のSPACE入力で発射・連打防止・クリア後のLevel2遷移と再発射。
- テスト専用関数を削除した後のBallとPaddleの警告なしコンパイル。
- 画面キャプチャでの21本の青い法線矢印。確認後は表示処理を解除済みです。

詳細テスト記録と画面アーカイブはローカルの`Saved/CodexMCP`、`Saved/ScreenArchive`に保存しています。
