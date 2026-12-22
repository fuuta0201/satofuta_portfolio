# Futa Sato Portfolio

佐藤楓太のポートフォリオサイトを全面刷新するプロジェクトです。Astroのstatic outputを基礎に、公開ページはclient JavaScriptへ依存せず、プロフィールとWorksを型付きJSONから生成します。

背景、仕様、判断、ロードマップの正本は[`docs/PROJECT.md`](docs/PROJECT.md)、タスク単位の計画と検証証拠は[`docs/tasks/`](docs/tasks/)を参照してください。

## 技術構成

- Astro 7 static output
- TypeScript 6
- JSON Content Collections
- native CSS
- Cloudflare Workers Static Assets向け`dist/`

runtimeはNode.js 26.15.1 LTS、package managerはnpm 11.20.0に固定しています。

## Setup

```bash
fnm use --install-if-missing
npm install --global npm@11.20.0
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

作品画像はWebPで `public/images/works/` に置き、JSONにデスクトップ版・モバイル版それぞれのパスと実寸を記載します。ビルド時にファイルの存在、WebP形式、実寸を検証します。

共有用のOGP画像は `public/og-image.png` です。画像内の文言を変更するときはSVGの編集元と、`BaseLayout.astro` の画像代替テキストも更新します。

```bash
rsvg-convert design/assets/og-image.svg -o public/og-image.png
```

## Verification

| command          | 内容                                                      |
| ---------------- | --------------------------------------------------------- |
| `npm run format` | Prettierを適用                                            |
| `npm run lint`   | ESLintを実行                                              |
| `npm run check`  | Prettier確認、ESLint、Astro／TypeScript、production build |
| `npm run build`  | `/`、`/works`、`/404.html`を`dist/`へstatic生成           |

常設のコード品質チェックは `npm run check` で実行します。E2E、interaction、unit、Lighthouse等は、具体的な必要性が生じた場合に追加します。

repository harnessの検証は次のcommandです。

```bash
python3 scripts/check_harness.py --mode project
```

## 公開前のローカル確認

クリーンなチェックアウトで次を実行します。最後のコマンドはビルド済みの `dist/` を配信します。

```bash
fnm use --install-if-missing
npm ci
SITE_URL= npm run check
npm run preview -- --host 127.0.0.1
```

- `http://127.0.0.1:4321/` からAboutとWorksへ移動し、Worksの4件、画面幅ごとの画像、外部リンクの表示と遷移先を確認します。キーボードで操作し、JavaScriptを無効にした場合も主要導線を確認します。
- `dist/` に `index.html`、`works/index.html`、`404.html`、`favicon.svg`、`og-image.png` があることを確認します。HTMLが参照するCSS、画像、スクリプトが読み込めることと、ブラウザーのNetworkで分析リクエストやCookieがないことを確認します。404は生成HTMLでホームに戻るリンクを確認し、未知のパスのHTTPステータスはCloudflare Previewで確認します。
- 3ページのタイトルと説明を確認し、URL未設定のビルドではcanonical、`og:url`、画像URLが省略されていることを確認します。本番用のメタデータを検証する場合は、以下の例の値を確認対象のHTTPSオリジンに置き換えて再ビルドします。

```bash
SITE_URL=https://portfolio.example.com npm run build
```

トップと `/works/` のcanonical・`og:url` が確認対象のオリジンを指すこと、`og:image` と `twitter:image` が同じオリジンの `/og-image.png` を指すこと、404にはcanonicalがなく `noindex, nofollow` があることを確認します。検証用オリジンで生成した成果物の用途はローカル確認です。

## Cloudflareでの公開手順

`wrangler.jsonc` は `dist/` をWorkers Static Assetsで配信する設定です。アカウント接続、本番デプロイ、DNS変更、Netlifyからの切り替えは、それぞれ承認を得てから実施します。公開先と切り替えの判断はプロジェクト台帳で管理します。 [公開と運用](docs/PROJECT.md#11-delivery-and-operations)

### Workers Buildsの設定

Workers Buildsは `.node-version` のNode.jsと `package.json` の `packageManager` に指定したnpmを使います。`wrangler.jsonc` のトップレベルに静的アセットの設定と空の `previews` を置いています。 [ビルド環境のバージョン指定](https://developers.cloudflare.com/workers/ci-cd/builds/build-image/#package-manager-versions)・[Previewの設定](https://developers.cloudflare.com/workers/previews/configuration/#what-goes-in-the-previews-block)

| 項目                           | 設定                                                                                       |
| ------------------------------ | ------------------------------------------------------------------------------------------ |
| ルートディレクトリ             | リポジトリルート                                                                           |
| Node.js                        | `.node-version` のバージョン。ビルドログでNode.jsとnpmのバージョンを確認                   |
| 依存のインストール             | `SKIP_DEPENDENCY_INSTALL=1` をビルド変数に設定し、ビルドコマンドで `npm ci` を実行         |
| ビルドコマンド                 | `npm ci && npm run check`                                                                  |
| 本番ブランチ・デプロイコマンド | `main`、`npx wrangler deploy`                                                              |
| Preview・Previewコマンド       | 自動Previewは現在オフ。`develop` に限定できる場合に有効にし、`npx wrangler preview` を使用 |
| `SITE_URL`                     | 本番ビルドにだけ、承認済みの公開HTTPSオリジンを設定。Previewでは未設定                     |

Cloudflare接続時に、ビルド変数の本番・Previewそれぞれの設定と、`main` へのマージ前に必要なGitHubチェックが実際に有効かを確認します。 [Workers Buildsの設定](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/)・[ビルド環境](https://developers.cloudflare.com/workers/ci-cd/builds/build-image/)・[ブランチ設定](https://developers.cloudflare.com/workers/ci-cd/builds/build-branches/)

### Preview・本番のスモークテスト

1. Previewを使用するときは、対象コミットに対応する `workers.dev` のデプロイURLを使い、トップとWorksのHTTPレスポンスに `X-Robots-Tag: noindex` があることを確認します。HTMLではcanonical、`og:url`、共有画像URLが省略されていることも確認します。 [Cloudflare Worker Previews](https://developers.cloudflare.com/workers/previews/)
2. トップと `/works/` はHTTP 200、`/works` は `/works/` へリダイレクト、未知のパスはカスタムページでHTTP 404になることを確認します。favicon、OGP、作品画像、HTMLが参照するCSS・スクリプトを取得できることも確認します。
3. 公開後は手順2を本番URLで実施します。トップとWorksがインデックス可能で、canonicalと `og:url` が承認済みURLを指すことを確認します。OGP画像の公開URLとSNSの共有プレビューも確認します。
4. コミットSHA、デプロイ先、CloudflareのバージョンID、確認時刻、結果を公開タスクに記録します。

### ロールバック

1. 公開前に対象コミットを控えます。Cloudflareに正常版がある場合は、直前の正常版のバージョンIDと復旧権限も確認します。初回公開で正常版がまだない場合は、Cloudflareのスモークテストと切り替え承認が済むまで現行Netlifyを公開先として維持し、問題が出たら切り替えを延期します。
2. 直前の正常版への復旧が必要になったら、Cloudflareの対象Workerの **Deployments** から、事前に確認したバージョンへの **Rollback** を実施します。 [Cloudflareのロールバック手順](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/)
3. 本番のスモークテストを再実行します。デプロイと復旧の両方向で、切り替え前に読み込んだHTMLからCSS・画像・スクリプトを取得できるか確認し、伝播中に発生した取得失敗は公開タスクへ記録します。復旧確認後に通常の公開手順を再開します。 [Cloudflareのバージョン差と静的アセット](https://developers.cloudflare.com/workers/versions-and-deployments/version-skew/)

## Repository workflow

- 作業前に`AGENTS.md`、`docs/PROJECT.md`、対象task fileを確認する
- 1 commitを最大1 task、または独立してreview／revertできるsubtaskへ分ける
- 各commit前に独立reviewとowner reviewを行う
- commit、push、deploy、外部service変更はそれぞれ明示承認後に実行する

`.codex/config.toml`を反映するには、このrepositoryをtrusted projectとして開き直し、Codexを再起動します。
