# Futa Sato Portfolio

佐藤楓太のポートフォリオサイトを全面刷新するプロジェクトです。Astroのstatic outputを基礎に、公開ページはclient JavaScriptへ依存せず、プロフィールとWorksを型付きJSONから生成します。

背景、仕様、判断、ロードマップの正本は[`docs/PROJECT.md`](docs/PROJECT.md)、タスク単位の計画と検証証拠は[`docs/tasks/`](docs/tasks/)を参照してください。

## 技術構成

- Astro 7 static output
- TypeScript 6
- JSON Content Collections
- native CSS
- Cloudflare Workers Static Assets向け`dist/`

runtimeはNode.js 26.13.1 LTS、package managerはnpmに固定しています。

## Setup

```bash
fnm use --install-if-missing
npm ci
```

## Development

```bash
npm run dev
```

- トップ: `http://localhost:4321/`
- Works: `http://localhost:4321/works/`

## Contentの更新

componentへ公開contentを直接埋め込まず、次のJSONを編集します。

- profile: `src/content/site/profile.json`
- Works: `src/content/works/*.json`
- schema: `src/content/schema.ts`
- collection全体の契約: `src/content/validate.ts`

Worksは現在、承認済み4件と表示順を`validate.ts`で固定しています。作品を追加・入れ替えするときはJSONだけでなく、collection contractも同じ変更単位で更新してください。

画像は`public/images/works/`へ配置し、JSONへdesktop／mobileのpathと実寸を記載します。build時にfileの存在とPNG実寸を検証します。

## Verification

| command          | 内容                                                      |
| ---------------- | --------------------------------------------------------- |
| `npm run format` | Prettierを適用                                            |
| `npm run lint`   | ESLintを実行                                              |
| `npm run check`  | Prettier確認、ESLint、Astro／TypeScript、production build |
| `npm run build`  | `/`、`/works`、`/404.html`を`dist/`へstatic生成           |

通常のcommit前確認は`npm run check`だけで完結します。E2E、interaction、unit、Lighthouse等は常設せず、具体的な必要性が生じた場合だけ追加します。

repository harnessの検証は次のcommandです。

```bash
python3 scripts/check_harness.py --mode project
```

## Static artifactとhosting

```bash
npm run build
npm run preview
```

`dist/`はserver runtimeを持たない移植可能なstatic artifactです。`wrangler.jsonc`はCloudflare Workers Static Assetsへ`dist/`を渡す契約だけを定義し、Worker script、runtime secret、analyticsは使用しません。

Cloudflare account接続、deploy、domain／DNS、現行Netlifyからの切り替えはrelease taskで別途承認して実施します。このリポジトリのcommandは外部環境を変更しません。

## Repository workflow

- 作業前に`AGENTS.md`、`docs/PROJECT.md`、対象task fileを確認する
- 1 commitを最大1 task、または独立してreview／revertできるsubtaskへ分ける
- 各commit前に独立reviewとowner reviewを行う
- commit、push、deploy、外部service変更はそれぞれ明示承認後に実行する

`.codex/config.toml`を反映するには、このrepositoryをtrusted projectとして開き直し、Codexを再起動します。
