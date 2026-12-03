# Futa Sato Portfolio

佐藤楓太のポートフォリオサイトを全面刷新するプロジェクトです。Astroのstatic outputを基礎に、公開ページはclient JavaScriptへ依存せず、プロフィールとWorksを型付きJSONから生成します。

背景、仕様、判断、ロードマップの正本は[`docs/PROJECT.md`](docs/PROJECT.md)、タスク単位の計画と検証証拠は[`docs/tasks/`](docs/tasks/)を参照してください。

## 技術構成

- Astro 7 static output
- TypeScript 6
- JSON Content Collections
- native CSS
- Vitest
- Storybook＋Playwright Chromium interaction test
- Playwright E2E（Chromium／Firefox／WebKit／mobile／no-JS／reduced motion）
- axe、Lighthouse CI、`web-vitals`
- Cloudflare Workers Static Assets向け`dist/`

runtimeはNode.js 26.13.1 LTS、package managerはnpmに固定しています。

## Setup

```bash
fnm use --install-if-missing
npm ci
```

Playwright browserが未導入の環境では、初回だけ次も実行します。

```bash
npx playwright install chromium firefox webkit
```

## Development

```bash
npm run dev
```

- トップ: `http://localhost:4321/`
- Works: `http://localhost:4321/works/`

componentを単独で確認する場合はStorybookを使います。

```bash
npm run storybook
```

## Contentの更新

componentへ公開contentを直接埋め込まず、次のJSONを編集します。

- profile: `src/content/site/profile.json`
- Works: `src/content/works/*.json`
- schema: `src/content/schema.ts`
- collection全体の契約: `src/content/validate.ts`

Worksは現在、承認済み4件と表示順を`validate.ts`で固定しています。作品を追加・入れ替えするときはJSONだけでなく、collection contractと`src/content/validate.test.ts`も同じ変更単位で更新してください。

画像は`public/images/works/`へ配置し、JSONへdesktop／mobileのpathと実寸を記載します。build時にfileの存在とPNG実寸を検証します。

## Verification

| command                   | 内容                                                                                          |
| ------------------------- | --------------------------------------------------------------------------------------------- |
| `npm run check`           | Prettier、ESLint、Astro／TypeScript、Storybook configの型検査                                 |
| `npm test`                | content contract unit test＋Storybook interaction test                                        |
| `npm run build`           | `/`、`/works`、`/404.html`を`dist/`へstatic生成                                               |
| `npm run check:artifact`  | client script、broken local asset、server runtime、performance probe、Wrangler contractを検証 |
| `npm run test:e2e`        | 3 engine、mobile、no-JS、reduced motion、keyboard、broken image、axe                          |
| `npm run performance`     | 固定mobile条件のWeb Vitals 5 session＋2 route×3回のLighthouse                                 |
| `npm run build:storybook` | Storybookのstatic artifactを生成                                                              |
| `npm run check:all`       | 上記の主要自動品質gateを一括実行                                                              |

browser serverやLighthouseを使うcommandはlocal portを使用します。`npm run performance`が注入する計測codeはPlaywrightのtest session内だけに存在し、公開用`dist/`には含まれません。

repository harnessの検証は次のcommandです。

```bash
python3 scripts/check_harness.py --mode project
python3 -m unittest scripts/test_check_harness.py
```

## Static artifactとhosting

```bash
npm run build
npm run check:artifact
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
