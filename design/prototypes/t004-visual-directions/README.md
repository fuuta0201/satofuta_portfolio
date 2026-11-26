# T-004 Visual Direction Prototype

production framework選定前に、合意済みのIAとvisual languageを比較するための破棄可能なstatic prototypeです。

- A: Signal Grid — warm neutral、強いgrid、最もeditorial
- B: Blueprint Index — blue／navy、technical labelと構造線を強調
- C: Kinetic Archive — 非対称、italic、形状変化を強めたexpressive案（owner選択）

初期表示は選択済みのCです。右下のA／B／Cで同じcontentの方向性を引き続き比較できます。topのfeatured visualには確定したcaptureを使用しています。production code、framework、font、color tokenの最終決定には使いません。

`works.html`は選択済みCを4作品の縦型editorial layoutへ展開したresponsive prototypeです。Freestyle 栁屋商会とmy-ramenは公開画面のcapture、app-design-harness-templateとenvsampleはcode-nativeな図解を使用します。my-ramenはdesktop captureを全breakpointでart directionして使用します。

```bash
python3 -m http.server 4173 --directory design/prototypes/t004-visual-directions
```
