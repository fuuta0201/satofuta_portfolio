# Futa Sato Portfolio

佐藤楓太のポートフォリオサイトを全面刷新するプロジェクトです。

既存のAstroアプリケーション撤去、ハーネス初期化、product discoveryは完了しました。現在は情報設計とvisual directionを先に決め、その要件から技術スタックと公開基盤を選び直す段階です。アプリケーションの開発・build commandはまだありません。

## 現在地

- 作業ブランチ: `feature/site-renewal`
- 現在フェーズ: `P3` experience／design system
- 次のタスク: 情報設計とvisual directionの確定
- framework／hosting: 未決定。Astro、Next.js、Void、Cloudflare、Vercel等をdesign要件から比較予定

背景、仕様、判断、ロードマップの正本は [`docs/PROJECT.md`](docs/PROJECT.md)、タスク単位の計画と検証証拠は [`docs/tasks/`](docs/tasks/) を参照してください。

## Harness check

```bash
python3 scripts/check_harness.py --mode project
python3 -m unittest scripts/test_check_harness.py
```

`.codex/config.toml` を反映するには、このリポジトリをtrusted projectとして開き直したうえでCodexを再起動します。

## Development

フレームワーク、package manager、application test、hostingは未決定です。選定完了後に、再現可能なinstall、development、integrated check、build、previewのcommandをここへ追加します。
