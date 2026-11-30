# Futa Sato Portfolio

佐藤楓太のポートフォリオサイトを全面刷新するプロジェクトです。

既存applicationの撤去、product discovery、experience design、初回releaseの技術選定まで完了しました。次は承認済み要件を実装へ渡すapplication foundationを構築します。

## 現在地

- 作業ブランチ: `feature/site-renewal`
- 現在フェーズ: `P4` foundation／implementation
- 実行中タスク: `T-005` application foundationの構築
- framework／hosting: Astro static output／Cloudflare Workers Static Assets＋Workers Builds
- runtime／package manager: Node.js 26.13.1 LTS（`.node-version`）／npm

背景、仕様、判断、ロードマップの正本は [`docs/PROJECT.md`](docs/PROJECT.md)、タスク単位の計画と検証証拠は [`docs/tasks/`](docs/tasks/) を参照してください。

## Harness check

```bash
python3 scripts/check_harness.py --mode project
python3 -m unittest scripts/test_check_harness.py
```

`.codex/config.toml` を反映するには、このリポジトリをtrusted projectとして開き直したうえでCodexを再起動します。

## Development

application foundationは未実装で、現時点では`package.json`と`package-lock.json`もありません。`npm ci`を含むdevelopment、integrated check、build、preview commandはfoundation taskで追加します。
