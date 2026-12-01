# Futa Sato Portfolio Renewal — Project Control Document

最終更新: 2026-12-01

この文書は背景、仕様、設計、phase、意思決定、未解決事項、現在地、task索引の正本です。taskごとの計画と証拠は `docs/tasks/` が所有します。未確認情報は仮説、未決定、要確認として管理します。

## 0. Current snapshot

| 項目 | 内容 |
| --- | --- |
| プロジェクト名 | Futa Sato Portfolio Renewal |
| 種別 | website |
| 現在フェーズ | `P4` foundation／implementation |
| 実行中タスク | `T-005`（in_progress） |
| 次のreadyタスク | なし |
| blocker | なし |
| 最終検証 | 2026-12-01: T-005の3 engine／mobile／no-JS／reduced motion／axe E2E、mobile固定条件のWeb Vitals 5 session、Lighthouse 3回、static artifactを確認 |
| 次に行うこと | browser／品質検証基盤のcommit候補をowner reviewし、承認後にcommitする |

## 1. Background and problem

### 1.1 Background

既存のポートフォリオはAstro 4を中心に構築されている。現行コード、技術スタック、デザイン、情報設計、デプロイ先を前提にせず全体を再構築する。`refactor/renewal` は実装元として流用しないが、トップ画面をスクロールなしで成立させる構成は参考候補とする。

### 1.2 Problem statement

現行サイトが、現在の経歴、能力、制作実績、仕事への姿勢を適切に伝え、閲覧者が短時間で佐藤楓太を理解して次の行動へ進める状態か確認できていない。また、技術・運用・公開基盤の選定根拠と継続的な更新手順が文書化されていない。

### 1.3 Evidence and assumptions

| ID | 種別 | 内容 | 根拠／確認方法 | 状態 |
| --- | --- | --- | --- | --- |
| C-001 | 確認済み | `main`はAstro 4、TypeScript、Sass、GSAP、Lenis、Netlify adapterを使用する | 2026-11-18の`main`のmanifestとconfig | 確認済み |
| C-002 | 確認済み | 現行サイトにはAbout、Skills、Works、Contactがある | `main`のcomponents | 確認済み |
| C-003 | 確認済み | `https://futasato-portfolio.netlify.app/`はNetlifyから公開されている | 2026-11-18にHTTP 200、`server: Netlify`、公開HTMLをread-only確認 | 確認済み |
| C-004 | 確認済み | 最優先の閲覧者は、採用・協業等の文脈を問わず成果を評価するエンジニアである | 2026-11-18のowner回答 | 確認済み |
| C-005 | 確認済み | `refactor/renewal`はフルビューポートのトップを試作している | branch内のindex page | 確認済み |
| C-006 | 確認済み | contentだけでなくportfolio自体を、デザイン力と開発力の証拠として見せる | 2026-11-18のowner回答 | 確認済み |
| C-007 | 確認済み | 最優先の行動はサイト内を巡回し、実装や表現を発見すること。仕事募集用資料ではなく継続する個人開発・制作物として感じさせる | 2026-11-18のowner回答 | 確認済み |
| C-008 | 確認済み | AboutとWorksは残す。独立したSkillsの大きな訴求はやめ、各Worksで使用技術と実践の証拠を示す | 2026-11-18のowner回答 | 確認済み |
| C-009 | 確認済み | 大きなContact領域とメールアドレス直書きは廃止する。GitHubをicon導線で掲載し、将来Zenn／Qiita等を追加できる余地を持たせる | 2026-11-18のowner回答 | 確認済み |
| C-010 | 確認済み | 掲載WorksはFreestyle 栁屋商会、my-ramen、envsample、app-design-harness-templateの4件とする | 2026-11-18のowner回答とGitHub repository確認 | 確認済み |
| C-011 | 確認済み | Worksの表示優先順位はFreestyle 栁屋商会、app-design-harness-template、envsample、my-ramenの順とする | 2026-11-18のowner回答 | 確認済み |
| C-012 | 確認済み | Aboutは現職と現在の活動を中心にし、学生時代は高専の電子制御専攻と深層学習研究の短い背景に留める | 2026-11-18のowner回答 | 確認済み |
| C-013 | 確認済み | smartphone／tablet／PCの最新主要browserを対象とし、motionは積極的に使うがreduced motionと非阻害性を必須にする | 2026-11-18のowner承認 | 確認済み |
| C-014 | 確認済み | 旧profile画像、作品screenshot、OGP、faviconは流用せず刷新する。画像が実際に必要になった時点で、用途と制作条件をownerへ具体的に依頼する | 2026-11-19のowner回答 | 確認済み |
| C-015 | 確認済み | profileやWorks等のcontentはownerがsource codeを直接編集して更新できる。CMSは不要で、JSON、Markdown、TypeScript等の構造化fileとしてUI実装から分離する | 2026-11-19のowner回答 | 確認済み |
| C-016 | 確認済み | `main`の公開URL／canonicalはNetlify subdomainで、repository内に独自domain、DNS、analytics設定は確認できない | 2026-11-19に`main`のREADME、layout、configをread-only確認。service側設定の有無は未確認 | 一部確認済み |
| C-017 | 確認済み | hostingは無料枠で運用できることを必須とし、deploy serverへ費用をかけない。独自domainは現時点では必須にせず、必要になった場合に別途取得を検討する | 2026-11-19のowner回答 | 確認済み |
| C-018 | 確認済み | 新サイトにaccess analyticsは導入しない | 2026-11-19のowner回答 | 確認済み |
| C-019 | 確認済み | 公開pageのaccessibility基準としてWCAG 2.2 AAを採用する | 2026-11-19のowner承認 | 確認済み |
| C-020 | 確認済み | performance budgetは主要pageのmobile Lighthouse Performance 90以上、LCP 2.5秒以下、INP 200ms以下、CLS 0.1以下とする | 2026-11-19のowner承認。`web.dev/articles/vitals`、`web.dev/codelabs/measuring-inp`、`developer.chrome.com/docs/lighthouse/performance/performance-scoring`を確認 | 確認済み |
| C-021 | 確認済み | frameworkとhostingはvisual／interaction要件を先に決めてから選ぶ。Astro、Next.js、Void、Cloudflare、Vercel等を現時点で固定しない | 2026-11-19のowner回答 | 確認済み |
| C-022 | 確認済み | ownerは職務でNext.jsを使用しており、独自抽象より標準的なWeb APIに近い開発にも関心がある。ただし必須条件ではなく選定軸の一つとする | 2026-11-19のowner回答 | 確認済み |
| C-023 | 確認済み | 将来、認証付き管理画面からWorksをDBへ投稿し、再buildで公開側へ静的反映する発展案がある。投稿頻度は低く、即時反映は不要 | 2026-11-19のowner回答 | 確認済み |
| C-024 | 確認済み | 初回releaseは公開ポートフォリオと見た目の完成を優先し、管理画面、DB、session、monorepo化は後続候補とする | 2026-11-19のowner回答 | 確認済み |

## 2. Outcomes, scope, and success

### 2.1 Goals

- `G-001`: エンジニアが短時間で人物像、専門性、代表実績を理解し、デザインと開発の両面で高い実行力があると具体的な根拠から判断できるポートフォリオにする。
- `G-002`: 更新、検証、preview、公開、rollbackを再現できる保守可能な開発・運用基盤を確立する。
- `G-003`: 掲載内容だけでなく、情報設計、visual、interaction、実装品質、検証証拠を含むサイト自体を一つの代表作品として成立させる。

### 2.2 Success measures

| ID | 指標 | 基準値 | 目標 | 計測方法 | 判定時期 |
| --- | --- | --- | --- | --- | --- |
| K-001 | 理解可能性 | 未計測 | 実装に関与していない対象engineer 3名中2名以上が、5分間の自由探索後に、現職／活動、強み2点、代表Works 2件を補足説明なしで回答できる | 下記共通review contractの質問と回答記録 | design承認時とrelease前 |
| K-002 | 能力の証拠性 | 未計測 | 同3名中2名以上が、デザイン力と開発力について各1件以上の具体的根拠を挙げ、「さらに詳しく見る価値」を5段階中4以上と評価する | 下記共通review contractの根拠、評価、理由を記録 | design承認時とrelease前 |
| K-003 | 主要品質gate | 未整備 | accessibility、performance、build、主要journeyの承認済み基準を満たす | 自動検証と手動review | release候補ごと |
| K-004 | 更新可能性 | 手順なし | READMEと正本からlocal検証とpreviewを再現できる | clean environmentで確認 | foundation完了時 |
| K-005 | 探索性 | 未計測 | 同3名中2名以上が、5分間の自由探索でAboutと2件以上のWorksへ到達し、実装または表現上の発見を1件以上説明できる | 下記共通review contractの観察記録 | IA承認時とrelease前 |

K-001、K-002、K-005は、実装に関与していないWeb engineer 3名を対象に、説明や誘導を行わない5分間の自由探索で同時に評価する。開始URL、device区分、質問文、訪問箇所、発見、回答、5段階評価を記録し、experience design taskで質問票と記録様式を固定する。access analyticsは用いずreview session内の観察だけを記録する。

### 2.3 In scope

- 目的、対象利用者、情報設計、content、visual、interactionの再設計。
- 技術スタック、testing、CMSの要否、hosting／deploymentの比較と選定。
- application実装、移行、検証、preview、本番公開とrollback設計。
- 現行サイトから保持する事実、実績、URL、assetsの棚卸し。

### 2.4 Non-goals

- `main`または`refactor/renewal`の既存実装を新サイトのコードベースとして継続改修すること。
- 要件比較前にAstro、Vue、React、Netlifyなど特定製品の採用を固定すること。
- 本人の確認なしに経歴、実績、問い合わせ導線を公開情報として確定すること。
- 就職活動向けの自己評価型Skills一覧をそのまま再現すること。
- 初回releaseでWorks管理画面、認証、session、DB、monorepoを必須実装すること。

## 3. Users and journeys

| ID | 利用者／役割 | 主な目的 | 重要な状況・制約 |
| --- | --- | --- | --- |
| U-001 | 成果を評価するエンジニア | デザインと開発の力量、判断過程、実績、人物像を短時間で見極める | 転職時の技術面接官、協業候補、同業者等を含む。モバイルを含む短時間閲覧 |
| U-002 | 佐藤楓太 | 実績とプロフィールを安全かつ継続的に更新する | 個人運用で費用と保守負荷を抑える |

| ID | 開始条件 | 行動 | 期待結果 | 失敗／復帰経路 |
| --- | --- | --- | --- | --- |
| J-001 | エンジニアが外部リンクまたは検索から訪問 | トップを入口にサイト内を巡回し、content、interaction、実装上の工夫を段階的に発見する | デザイン／開発の具体的な証拠を複数発見し、サイト自体が継続する個人開発・制作物だと理解する | 明確なnavigationと現在地から、主要情報へ直接移動または探索を継続できる |
| J-002 | 実績を更新したい | contentを変更し検証して公開する | 再現可能な手順で安全に更新できる | previewと直前正常版へのrollbackができる |

## 4. Requirements

### 4.1 Functional requirements

| ID | 要件 | 優先度 | 受け入れ条件 | 関連journey |
| --- | --- | --- | --- | --- |
| FR-001 | 人物概要、専門性、代表実績を提示する | must | 承認済みcontentと情報設計に従い主要viewportで到達できる | `J-001` |
| FR-002 | サイト内を巡回できる探索導線を提供する | must | keyboardとpointerで利用でき、現在地、移動先、戻り方が理解できる。主要contentへ直接到達する経路も失わない | `J-001` |
| FR-003 | 実績とプロフィールをsource codeから更新できる | must | profile／Works等をcomponentへ直接埋め込まず、JSON、Markdown、TypeScript等の独立した構造化content fileで管理する。CMSなしで編集でき、schema／type等のvalidationとpreview手順がある。具体的な形式はtechnology taskで決定する | `J-002` |
| FR-004 | トップの初期viewportを探索の入口にする | should | 主要viewportでサイトの主旨と巡回を始める導線がスクロールなしに認識できる。詳細はdesign taskで決定 | `J-001` |
| FR-005 | サイト自体をデザイン力と開発力の証拠にする | must | 承認済みdesign rationale、interaction、実装品質、検証証拠が成果として一貫し、engineering reviewで具体的に説明できる | `J-001` |
| FR-006 | 巡回に応じて新しい実装や表現を発見できる | must | 各発見がcontentまたは能力の理解を深め、主要情報を隠すだけの仕掛けや利用を妨げる演出にならない。motionを減らしても情報と操作を失わない | `J-001` |
| FR-007 | AboutとWorksを主要contentとして提供する | must | Aboutは現在のWebフロントエンド業務、個人開発、関心領域を中心に伝え、学生時代は高専電子制御専攻と深層学習研究の短い背景に留める。Worksは各制作物の背景、担当、判断、成果、使用技術を根拠とともに示す | `J-001` |
| FR-008 | skillを実践の文脈で示す | must | 独立した習熟度の星評価に依存せず、各Worksとサイト自体の実装から使用技術と役割を確認できる | `J-001` |
| FR-009 | 外部profileリンクを拡張可能に提供する | must | GitHubを識別可能なiconとaccessible name付きlinkで提供し、Zenn／Qiita等はURLが設定されたものだけ追加できる。未設定serviceの空linkは表示しない | `J-001` |
| FR-010 | Worksごとに公開可能な証拠へ接続する | must | 公開repository、公開site、live demoのうち存在するものだけを明示してlinkし、private repositoryや存在しないURLをsource linkとして表示しない | `J-001` |
| FR-011 | 新規画像assetを必要十分な仕様で準備する | must | design／content contractで必要性が確定してから、用途、枚数、幅×高さまたはaspect ratioと最低解像度、format、crop、背景／透過、権利条件、代替textの扱いをownerへ提示する。条件未確定の画像を先行依頼しない | `J-001`, `J-002` |

### 4.2 Quality attributes

| ID | 属性 | 基準／予算 | 検証方法 | 適用範囲 |
| --- | --- | --- | --- | --- |
| QR-001 | accessibility | WCAG 2.2 AA。keyboard操作、focus visibility、semantic structure、contrast、accessible name、motion代替を含む | static、interaction、keyboard、screen reader、manual visual確認 | 公開page |
| QR-002 | performance | production buildの主要pageでmobile Lighthouse Performance 90以上、TBT 200ms以下、LCP 2.5秒以下、CLS 0.1以下。主要interactionをすべて実行したlab sessionのINP 200ms以下。motion／演出を含めて予算内に収める | Lighthouseは同一環境で3回計測した中央値。INPはtest session限定で注入する`web-vitals` attributionにより、固定した主要interactionを各session 1回以上実行する5 sessionの最大値を測る。Chrome version、mobile CPU／network条件、route、interactionはfoundation taskで固定する。CrUX field dataが得られる場合はmobile／desktop別75 percentileも参考確認する | 主要route／主要interaction |
| QR-003 | security/privacy | secretをclientやGitへ含めず、access analytics、分析用Cookie、tracking scriptを導入しない。個人メールアドレスを直接掲載しない | dependency、headers、data flow／public content review | buildと公開環境 |
| QR-004 | reliability/recovery | previewと直前正常版へのrollback方法を持つ | release rehearsal | hosting／deployment |
| QR-005 | compatibility | smartphone／tablet／PC。release時点のChrome、Edge、Firefox、Safari、iOS Safari、Android Chromeの現行stableを対象とし、legacy browserは保証しない | 自動browser matrixと代表実機確認 | 主要journey |
| QR-006 | motion | 表現と探索のため積極的に使用できるが、`prefers-reduced-motion`で非本質motionを抑制し、motionなしでも同じ情報と操作を提供する。操作待ち、focus阻害、scroll hijackを必須にしない | interaction test、reduced-motion E2E、manual review | 全public experience |

### 4.3 Harness template requirements

| ID | 要件 | 受け入れ条件 |
| --- | --- | --- |
| HR-001 | 正本の責務を一元化する | project context／spec／task索引は `docs/PROJECT.md`、task詳細／証拠は `docs/tasks/` が所有する |
| HR-002 | 常時規約と反復手順を分離する | `AGENTS.md`が短い入口、`.agents/skills/`が必要時に読む工程を所有する |
| HR-003 | 仕様駆動で進行する | 全実装taskが仕様ID、scope、plan、承認、受け入れ条件、検証、review分類を持つ |
| HR-004 | 独立reviewを必須化する | 各commit前に実装会話を継承しないreviewerが現在のHEADとcommit候補の未commit差分を確認し、task完了前にはtask開始baseから最終HEADまでの変更全体も確認する |
| HR-005 | commit前にowner reviewを必須化する | 各commit候補で変更／作成／削除fileと目的、検証、独立review、commit予定message、影響を提示し、ownerの明示的なOK後にだけcommitする |
| HR-006 | 技術選定を固定しない | framework、hosting、CMS、test製品を要件から選定する |
| HR-007 | projectを検証できる | validatorがplaceholder、未登録文書、索引不整合を検出する |
| HR-008 | Plan承認後にcommit候補まで自動実装する | 書き込み前にplan approvalを必須とし、承認scope内は計画した1 commit分のdependency導入、実装、検証、独立reviewまで追加承認なく進める。commitと次の単位への着手はowner approvalを待つ |
| HR-009 | taskをdocs配下へ集約する | task正本、雛形、運用説明を `docs/tasks/` に置く |
| HR-010 | 成果物の言語とcommentを統一する | commit、code comment、PR、documentationは日本語とし、commentは必要なwhyだけを書く |
| HR-011 | PR作成手順を再利用可能にする | PR Skillが概要、commit単位の実装、test、review観点を日本語で生成する |
| HR-012 | GitHub操作を標準化する | local Gitは`git`、GitHub操作は`gh`を使い、高影響操作は別承認を得る |
| HR-013 | ハーネスを安全に導入できる | 既存資産を調査し、専用branchでファイル単位に統合し、project modeと独立reviewで検証する |

## 5. Constraints and external dependencies

| ID | 種別 | 内容 | 所有者 | 変更権限 | 障害時の扱い |
| --- | --- | --- | --- | --- | --- |
| X-001 | constraint | GitHub repositoryと既存履歴を維持する | owner | owner | `main`と既存branchから復旧する |
| X-002 | constraint | `feature/site-renewal`で全面刷新する | owner | owner | scope変更時は新しいplan approvalを得る |
| X-003 | dependency | 本人の経歴、実績、公開可能情報 | owner | owner | 未確認情報を公開仕様に昇格しない |
| X-004 | dependency | hosting、domain、DNSの現行状態 | owner／各service | owner | read-only調査後に移行計画を作る |
| X-005 | constraint | hostingは通常運用を無料枠内で成立させ、deploy serverの月額費用を発生させない。独自domainは初回releaseの必須条件にしない | owner | owner | 無料枠の制限、継続条件、超過時挙動をtechnology taskで比較し、課金が必要なら採用しない |

### Secrets and environments

初回releaseのapplicationはruntime secretを使用しない。Cloudflare Workers Buildsのrepository接続権限はCloudflare側で管理し、値を文書、Git、build logへ保存しない。将来API token等が必要になった場合は、変数名、用途、対象環境、Cloudflare／GitHubの保管場所だけを別taskで登録し、値は記録しない。

## 6. Existing-state inventory and preservation

| ID | 現行資産／挙動 | 所在・根拠 | 方針 | 移行後の検証 | 状態 |
| --- | --- | --- | --- | --- | --- |
| M-001 | 氏名、学校／専攻、機械学習研究、frontend／個人開発経験の旧profile文 | `main:src/components/About.astro` | About領域は保持する。学生中心の旧文は廃止し、現職、現在の活動、関心を中心に全面更新する | content review | change |
| M-002 | HTML、CSS／Sass、JavaScript、Vue／Nuxt、Astro、React／Next、TypeScript、WordPress、Python、Docker、Git、Linux等の旧skill評価 | `main:src/components/Skills.astro` | 独立Skills領域と星評価は廃止し、使用技術を各Worksの背景、役割、判断、成果へ統合する | Works content review | retire／integrate |
| M-003 | Freestyle 栁屋商会、BUYMA自動出品ツール、旧portfolioの3実績 | `main:src/components/Works.astro` | Freestyle 栁屋商会だけを更新して保持し、BUYMA自動出品ツールと旧portfolioは掲載対象から外す。新たに3作品を追加する | owner reviewとlink check | change |
| M-004 | GitHub profile `fuuta0201` | `main:src/components/About.astro` | iconによる外部profile導線として保持し、将来Zenn／Qiita等を同じcontractで追加可能にする | accessible nameとlink check | preserve／extend |
| M-005 | Gmailのcontact導線 | `main:src/components/Contact.astro`と公開HTML | 独立Contact領域とメールアドレス直書きを廃止する | public content review | retire |
| M-006 | profile、実績、OGP、favicon画像 | `main:public/` | 旧assetは流用せず刷新する。designで必要性が確定した時点で、用途・枚数・寸法／比率・format・crop等をownerへ依頼する | asset briefとvisual／content review | retire／recreate |
| M-007 | Netlify公開siteと旧URL | 2026-11-18のHTTP headers／公開HTML | development中は現状維持。release taskでCloudflare smoke後にpublication URL、canonical、Netlify redirect／archive、緊急fallbackをowner承認する | service設定、canonical、redirect、production smoke | 稼働中／cutover未決定 |
| M-008 | フルビューポートのトップ構成 | `refactor/renewal` | コードは破棄し、design探索の参考候補だけ保持 | responsive visual review | 参考候補 |
| M-009 | 旧application codeとdependencies | `main`と`refactor/renewal` | 新branchでは削除しGit履歴のみ保持 | tracked treeと履歴を確認 | 撤去済み |

### About content

| 項目 | 公開内容 | 優先度 | 状態 |
| --- | --- | --- | --- |
| 現職 | Webフロントエンドエンジニア | primary | confirmed |
| 業務 | Web application、Web siteの開発 | primary | confirmed |
| 個人開発 | Web applicationを中心に開発 | primary | confirmed |
| 関心 | Web技術、full-stack framework、platformに依存しないtool、開発手法、AI development | primary | confirmed |
| 学歴背景 | 高専出身、電子制御専攻 | secondary／brief | confirmed |
| 研究背景 | 深層学習 | secondary／brief | confirmed |
| その他経験 | Web application、Web site、LP | secondary | confirmed |

### Works inventory

| ID | 優先 | 作品 | 公開先／根拠 | 中心となる説明 | source公開 | 状態 |
| --- | --- | --- | --- | --- | --- | --- |
| W-001 | 1 | Freestyle 栁屋商会 | `https://freestyle-yanagiya.jp/`、private repository `fuuta0201/freestyle-yanagiya.jp` | 本ハーネスを使用した最近のフルリニューアル。担当、判断、成果はowner確認後に確定 | private | include／featured |
| W-004 | 2 | app-design-harness-template | `https://github.com/fuuta0201/app-design-harness-template` | Web application開発を仕様駆動で進めるharness。portfolio renewalでも利用中 | public | include |
| W-003 | 3 | envsample | `https://github.com/fuuta0201/envsample` | localの`.env`からrepository共有用`.env.sample`を生成するtool | public | include |
| W-002 | 4 | my-ramen | `https://github.com/fuuta0201/my-ramen`、`https://fuuta0201.github.io/my-ramen/` | prompt engineeringを用いて開発したapplication。具体的な工程と成果はowner確認後に確定 | public | include |
| W-005 | - | BUYMA自動出品ツール | `main`の旧Works | 今回の掲載対象から外す | private／未確認 | retire |
| W-006 | - | 旧portfolio | `main`の旧Works | 新サイト自身へ置き換えるため独立Worksから外す | public site | retire |

## 7. Technology decisions

### 7.1 Selection criteria

- portfolio要件と品質属性への適合。
- 静的配信、SSR、client JavaScriptの必要量。
- content更新、preview、test、build、rollbackの再現性。
- 個人運用での保守負荷、security、vendor lock-in。通常運用、preview、必要なbuild／配信量を無料枠内で賄え、意図しない課金を避けられること。
- ownerの経験、学習価値、長期的なecosystem。
- `Request`／`Response`、`fetch`等の標準Web APIへ近い実装経験を得られるか。framework固有抽象とのtrade-off。
- designで確定するroute、motion、transition、island／hydration要件へ無理なく適合するか。

### 7.2 Candidate comparison and selection

2026-11-19の初回調査はproposalを撤回し、2026-11-21〜22に承認済みexperience要件を入力としてownerと一問ずつ再比較した。採用欄は確定判断、不採用欄は初回releaseで選ばない理由を示す。変動するversionと無料枠はfoundation／release時にも公式一次資料で再確認する。

#### Runtime and package manager

| 候補 | 適合性 | 判断 |
| --- | --- | --- |
| Node.js 26.13.1 LTS + npm | 高 | Astro、Storybook、axe、Vitest等のNode engineを満たし、2029年4月までのsupport予定がある。`.node-version`でfnmのruntimeを固定し、Node同梱npmと`package-lock.json`／`npm ci`で再現可能なinstallを作るため採用 |
| Node.js 24 LTS + npm | 高 | 現行toolchainを満たすが、26よりsupport期間が短い。新規foundationで古いLTSを選ぶ固有利益がないため不採用 |
| Node.js + pnpm／Yarn | 中 | workspaceや大規模dependencyで利点があるが、本projectは単一packageでありpackage manager自体の導入・version管理を増やす利益がないため不採用 |
| Bun／Deno | 低 | 今回採用するAstro／quality toolchainの公開contractがNode engineを基準にしている。runtime置換の検証負荷に対するproduct上の利益がないため比較対象から除外 |

#### Application framework

| 候補 | 適合性 | 利点 | リスク／不採用理由 | 検証根拠 | 結論 |
| --- | --- | --- | --- | --- | --- |
| Astro static output | 高 | build時HTML、component内のprocessed client scriptによる局所enhancement、schema付きContent Collectionsが`FR-003`とperformance budgetへ直接適合 | 旧siteと同じframework名でも設計を流用したと誤解されうる。Astro固有APIへの依存はcontent／page境界に限定する | 2026-11-21にrendering、client scripts、content collectionsの公式資料を再確認 | 採用 |
| Next.js static export／Vercel | 中 | React ecosystem、App Router、静的export、職務経験との連続性 | 2 routeのstatic siteにReact／App Router固有の抽象を加える利益がなく、static exportでは一部Next.js機能も使えない | 2026-11-21にstatic exportの公式資料を再確認 | 不採用 |
| native Void／Void + meta-framework | 中 | Vite／Cloudflare runtime、標準Web APIに近いserver route、将来のDB／auth／管理画面と同一toolchainでつながる | 初回releaseではserver、DB、authが不要で、full-stack／Cloudflare integrationとclient UI framework layerが過剰 | 2026-11-21にframework overview、SSG、Pages routingを再確認 | 初回releaseでは不採用。管理画面taskで再評価 |
| Nuxt prerender | 中 | Vue ecosystem、route単位のrendering control | UI frameworkを不要とした境界に対しVue runtimeとNuxt固有layerを追加する利益がない | 2026-11-19のNuxt rendering資料 | 不採用 |
| SvelteKit + adapter-static | 中 | 軽量なinteractive UIと静的adapter | UI frameworkを不要とした境界に対しSvelte runtimeと別のcontent schema構成を追加する利益がない | 2026-11-19のSvelteKit adapter資料 | 不採用 |

#### Content, styling, and motion

| 領域 | 採用 | 代替と不採用理由 | 要件への対応 |
| --- | --- | --- | --- |
| content | JSON + Astro Content Collections schema | 現在のAbout／Worksは一覧内で完結しrich textを必要としない。Markdownは将来長文が必要になった場合だけ追加し、MDXとCMSは初回releaseへ含めない | `FR-003`のUI分離、source編集、schema validation |
| styling | native CSS、custom properties、cascade layers、Astro scoped styles | Tailwindはutility contract、Sassはcompile dependencyを増やす。現在のCSSで要件を満たせ、visual実装自体を作品として示せるためbaselineにしない | `FR-005`、`QR-002`、`QR-006`の自由度とclient JavaScript予算 |
| motion | CSS／Web Animations API | Heroのpointer／scroll responseは標準client scriptとCSS変数で実装する。Motionはsequence、spring、SVG path等の不足が実装時に立証された場合だけ別途追加し、GSAPは初回releaseへ含めない | `FR-006`、`QR-001`、`QR-006`のprogressive enhancementとreduced motion |

#### Test toolchain

| layer／必要条件 | 採用 | 代替と不採用理由 | 公式根拠 |
| --- | --- | --- | --- |
| Astro／TypeScript／contentのstatic contract | `astro check`、TypeScript、ESLint、Prettier | `tsc`単独では`.astro` fileのdiagnosticを保証しない。formatter／lintは型検査と責務が異なるため併用 | Astro testing／type checking、`@astrojs/check` package contract |
| Vite変換と同じ条件のpure logic test | Vitest | `node:test`は追加dependency不要だが、Astroの`getViteConfig()`と同じ変換pipelineを共有しない。Jestは別のtransform設定が必要 | Astro testing guide、Vitest Why、Node test runner |
| componentのisolated state／interaction | Storybook + Vitest addon + Playwright Chromium | Hero、Navigation、Works item、Social linksをstoryで確認し、`play`関数でcomponent単位のkeyboard／pointer／stateを検証する。Astro integrationはcommunity-maintainedのためfoundationでscoped CSSとclient scriptの再現性を先に確認する | Storybook interaction testing、Vitest addon、supported frameworks |
| 3 engine、mobile、keyboard／focus／motionのbrowser test | Playwright | CypressもAstroの選択肢だが、`QR-005`が必要とするChromium／Firefox／WebKitとmobile profileを単一project matrixで直接構成できるPlaywrightを優先 | Astro testing guide、Playwright browsers／emulation |
| 実page状態の自動a11y scan | `@axe-core/playwright` + manual review | Lighthouse accessibilityだけでは操作後の各状態を任意のPlaywright stepでscanするcontractを作りにくい。自動scanだけでWCAG適合は主張しない | DequeのPlaywright integration |
| repeat可能なperformance budget | Lighthouse CI + test session限定`web-vitals` | raw Lighthouseの単発実行はvariance低減とCI assertionが不足する。LighthouseはINPをlabで直接保証しないため固定interactionの`web-vitals`を補完し、計測codeは公開artifactへ含めない | Lighthouse CI assertions／multiple runs、`QR-002`計測contract |

#### Hosting comparison

| 候補 | 無料運用 | preview／rollback | 主な制限・risk | 結論 |
| --- | --- | --- | --- | --- |
| Cloudflare Workers Static Assets + Workers Builds | 静的asset requestは無料・無制限。Freeはbuild 3,000分／月 | branch／PR Preview、version rollback。直近100 versionsを保持 | 20,000 assets／version、25 MiB／asset。Freeのbuild分枯渇後は新規build不能として保守的に扱う | 採用 |
| Cloudflare Pages | 静的asset requestは無料・無制限。Freeは500 builds／月 | PR Preview、production rollback。直近100 deploymentsを保持 | 新規Astro projectはCloudflare Workersを推奨している | 不採用 |
| Netlify Free | $0、300 credits／月のhard limit | Deploy Preview、atomic deploy rollback | production deploy、bandwidth、requestが同じcreditsを消費し、上限でaccount内projectが月末まで停止する | 不採用 |
| Vercel Hobby | $0、上限超過時はpause | Preview、直前productionへのrollback | personal／non-commercial条件があり、Astro static artifactに対するplatform固有利益がない | 不採用 |
| GitHub Pages | public repositoryで無料 | Git履歴から復旧 | PR Previewと即時rollbackが標準でなく、100 GB／月soft bandwidth等の制限がある | fallback |

### 7.3 Decision state

初回releaseのapplication modelは、全pageをbuild時に生成するstatic-firstとする。server runtime、API、DB、認証は持たせず、将来の管理画面は別段階で再評価する。application frameworkはAstroを採用し、static prerenderを基礎にHero等の必要箇所だけをAstro component内のprocessed client scriptで局所強化する。React／Vue等のclient UI frameworkと`client:*` hydrationは導入しない。公開contentはJSONへ統一し、Astro Content Collectionsのschemaでbuild時に検証する。stylingはnative CSS、motionはCSS／Web Animations APIをbaselineとする。runtimeは`.node-version`で固定したNode.js 26.13.1 LTS、package managerはnpmとする。quality toolchainは上表のstatic check、Vitest、Storybook、Playwright、axe、Lighthouse CIを採用する。hostingはCloudflare Workers Static Assets＋Workers Buildsとし、static `dist/`を配信する。application dependencyのexact versionはfoundationで互換性を確認して固定する。

## 8. Architecture and contracts

### 8.1 Confirmed boundaries

- 初回releaseはpublicなポートフォリオ体験を対象とし、管理画面、認証、session、DBは含めない。
- profile、Works、site metadata、外部linkはJSONへ分離し、Astro Content Collectionsのschemaでbuild時に検証する。UI componentへcontent値を埋め込まない。
- Astroは`/`と`/works`をbuild時にstatic HTMLへ生成し、Cloudflareへはself-containedな`dist/`だけを渡す。Cloudflare adapter、Worker script、SSR、runtime fetchを使わない。
- client JavaScriptはHeroのpointer／touch表現とsticky navigation stateへ限定し、Astro component内の標準scriptで実装する。本文、主要navigation、外部linkはprogressive enhancementを前提にする。
- analytics、tracking、問い合わせform、個人メール、初回releaseのruntime secretを公開側へ持ち込まない。
- local／CI buildにsecretは不要とする。Workers Buildsのrepository接続権限はCloudflare側で管理し、credentialをrepositoryやbuild logへ保存しない。

### 8.2 Future authoring option（initial release外）

- 将来は公開サイト、Works管理画面、共有content schemaを同一repositoryで管理するmonorepoを候補とする。
- 管理画面は本人だけが認証し、WorksをDBへ保存する。公開操作は再buildを起動し、公開サイトへ静的反映するため即時反映を要件にしない。
- Void／Cloudflareは候補の一つだが、native Void、Void + meta-framework、Vercel + Next.js等を管理画面の優先度が上がった時点で比較する。
- ID／passwordを平文環境変数と直接比較する自作認証を前提にしない。採用時はmanaged accessまたは実績あるauth library、password hash、HttpOnly／Secure／SameSite cookie、CSRF、rate limit、session rotation、secret管理を設計する。
- DBを正本にした場合のbuild trigger、失敗時の公開版維持、migration、backup、rollback、Gitとの責務分離を別taskで決める。

### 8.3 Data contracts

| ID | 対象 | 現時点のcontract | 未決定事項 |
| --- | --- | --- | --- |
| D-001 | Works | JSON entryをAstro Content Collections schemaで検証し、ID、表示順、summary、role、technology、optional links、media参照を持つ | 将来DB化する場合のmigration schema |
| D-002 | profile／site／external links | JSONをschemaで検証し、必須値、URL、公開可否を持つ。未設定serviceをrenderしない | 将来追加するZenn／Qiita等の実URL |
| D-003 | image metadata | JSONに用途、source、幅、高さ、alt／decorative区分を持たせ、欠落をbuildで検出する | foundationでのasset pipelineと最終format |
| D-004 | build artifact | Astroのstatic `dist/`。build失敗時はproductionを変更せず、branch Previewで検証し、直前正常versionへrollbackできる | foundationでversion skewを測るartifact testとrelease script |

## 9. Experience and design system

### 9.1 Information architecture / application structure

| ID | route / screen / flow | 目的 | 主な内容・操作 | entry / exit | 権限・状態 |
| --- | --- | --- | --- | --- | --- |
| IA-001 | `/` | 初期viewportを入口に人物像と価値を短時間で伝え、同じpage内のAboutへつなぐ | viewportの大部分を使うhero、主要導線、下端から覗くAbout、外部profile | 外部流入／page内About・Works一覧 | public |
| IA-002 | hybrid exploration flow | topとAboutは一続きにscrollし、Worksは専用一覧routeで巡回する | content、作品、実装／表現の発見 | `/`と`/works`を往復し、各作品の公開site／GitHubへ進む | public、direct access可能 |
| IA-003 | `/#about` | 現在の人物像、活動、制作姿勢を伝え、最優先作品へつなぐ | profile、背景、関心、GitHub／将来の発信先へのicon導線、Freestyle 栁屋商会のfeatured preview | heroからscroll／Works一覧または公開siteへの導線 | public、直接anchor到達可能 |
| IA-004 | `/works` | 4件の制作物を順番に眺め、概要と実物への導線を一覧内で理解する | 縦方向のeditorial layout。優先順位、概要、役割、代表visual、使用技術、存在する公開site／GitHub link | hero／About／各作品の外部公開先 | public、通常の縦scrollとkeyboardで利用可能 |

### 9.2 Visual direction

portfolio自体を継続する個人開発・代表作品として扱い、巡回するほど実装や表現を発見できる体験にする。装飾の多さではなく情報設計、visual hierarchy、interaction、responsive、実装品質の一貫性でデザイン力と開発力を示す。`refactor/renewal`の「初期viewportでheroと主要navigationを完結させる」考え方は探索入力とし、既存のdot背景、shiny text、dark mode、component実装は採用済み仕様として扱わない。

visualの土台はeditorial／preciseとし、大胆なtypography、明確なgrid、余白、読みやすいhierarchyで設計力を示す。digital laboratoryの要素は、番号、状態、座標、technical label、局所interaction／motion等として発見箇所へ限定し、常時全面を覆う装飾にはしない。

初期viewportはheroをほぼ画面いっぱいにし、下端からAboutの一部を覗かせる。hero単体の完成度を保ちながら、下に続くcontentをscroll indicatorだけに依存せず視覚的に伝える。

Aboutの後には最優先作品「Freestyle 栁屋商会」を1件だけ大きなfeatured workとして置き、公開siteとWorks一覧への入口にする。他3件の小型cardはtopへ並べず、`/works`で初めて発見できる情報量を残す。

`/works`は4作品を大きく縦に並べるeditorial layoutとし、scrollに応じて主役が次の作品へ移る。horizontal scrollやdragを必須にせず、作品ごとのlayout、typography、media、局所interactionに変化を付ける。表示順はW-001、W-004、W-003、W-002を維持する。

初回releaseでは作品ごとの詳細routeを設けない。個人開発の紹介として過剰なcase studyを要求せず、各作品のvisual、概要、役割、使用技術、主要linkを`/works`内で完結させる。公開site、live demo、GitHub repositoryは存在するものだけを明示して直接linkする。

### 9.3 Design tokens

| ID | category | semantic role | value / scale | accessibility notes | 状態 |
| --- | --- | --- | --- | --- | --- |
| DS-001 | color | light surface／ink／muted | `#F7F7F4`／`#111111`／`#666666` | ink 17.59:1、muted 5.35:1相当。本文はこの組合せを基準にする | approved |
| DS-002 | color | dark surface／ink | `#0B0B0D`／`#F4F4F0` | 17.83:1相当。intentional dark sectionだけに使用 | approved |
| DS-003 | color | electric blue accent | light上`#2D4BFF`、dark上のsmall text／iconは`#7187FF` | light上5.49:1、dark上6.19:1相当。large display shapeは`#2D4BFF`を維持できるが、normal textはsurface別tokenを使う | approved |
| DS-004 | visual language | editorial base／technical accent | 大胆なtype、12-columnを基準にしたgrid、広い余白、最大約2°の限定的な傾き | 情報hierarchyを装飾より優先し、本文blockは傾けない | approved |
| DS-005 | typography | modern sans + metadata monospace | 日本語／英語はsans。displayはfluid scale、本文は最低16px。番号、metadata、技術情報だけmonospace | font style／italicだけで意味を伝えず、本文のline-heightは1.5以上 | approved |
| DS-006 | spacing／shape | fluid gutter／section rhythm／radius | gutter `clamp(1.15rem, 4vw, 4.5rem)`、section block 7〜12rem相当、selected directionのradiusは最大1.5rem | 320pxからcontentがclipせず、200% zoomでも読む順序を維持 | approved |
| DS-007 | motion | editorial kinetic + one laboratory interaction | Heroの輪郭図形だけpointerへ約280msで追従。touchは最初のviewportのscrollへ僅かに連動。その他は通常scrollとCSS state | motionなしでも同じ情報、順序、操作を維持 | approved |

light／darkは利用者themeとして全画面を反転させず、contentの深度と場面転換を示すart directionとして使う。OS themeにかかわらず承認済み配色を維持し、dark sectionへ入る際の色変化はmotionを減らしても情報を失わない。

typographyはmodern sansの日本語／英語を主役にし、monospaceは作品番号、状態、日付、role、technology等のmetadataへ限定する。個性はfontの奇抜さではなく、大きなscale差、weight、意図的な改行、grid、余白から作る。

共通accentはelectric blue系とし、link、focus、active state、technical label等、意味のある状態へ限定する。light surfaceでは`#2D4BFF`、dark surfaceのnormal text／iconでは`#7187FF`を使い分け、旧proposalの`#3D50F5`は継承しない。

motionはeditorial kineticを主軸にし、大きな文字とsection transitionを通常の縦scrollへ同期する。cursor／pointerへ反応するlaboratory表現はHeroの輪郭図形だけに限定し、touch、keyboard、reduced motionでも情報と操作を失わない。scroll hijack、操作待ち、contentを初期状態で不可視にするrevealは採用しない。

### 9.4 Component contracts

| ID | component | responsibility | states / variants | accessibility | story/test | 状態 |
| --- | --- | --- | --- | --- | --- | --- |
| UI-001 | primary navigation | top／About／Works／GitHubへの移動 | hero minimal、sticky compact、current、focus | semantic `nav`、単一DOM、skip link、keyboard、focus visibility | direct access、scroll、Tab、reduced motion | approved contract |
| UI-002 | Hero | 人物名、職種、探索開始を初期viewportで伝える | desktop／touch／reduced motion | title文字は固定。輪郭図形はdecorativeで`aria-hidden`。主要linkは常時操作可能 | pointer、touch scroll、reduced motion、no-JS | approved contract |
| UI-003 | About | 現在の活動と関心を簡潔に伝える | responsive 2-column／1-column | semantic headingとlist。装飾順とDOMの読む順序を一致 | 320px、200% zoom、heading order | approved contract |
| UI-004 | Featured work | topでFreestyleだけを強く提示する | desktop／mobile media、dark surface | visualだけを唯一のlinkにせず、公開siteとWorks一覧をtext linkでも提供 | image failure、keyboard、external link | approved contract |
| UI-005 | Works entry | 一覧内で1作品のvisual、概要、role、technology、linkを完結させる | image、diagram、terminal、light／dark | article単位のheading。visual linkとtext linkにaccessible name。横scrollを必須にしない | 4 fixtures、missing optional link、mobile、keyboard | approved contract |
| UI-006 | external profile／work link | 公開site、live demo、GitHubへ移動 | configured／omitted、focus、visited | 新しいtabで開き、表示上は`↗`、accessible nameでは「新しいタブで開く」を明示。`rel="noreferrer"` | URL validation、Tab、name、target／rel | approved contract |
| UI-007 | Work media | 作品の実物またはcode-native表現を提示 | desktop／mobile source、image／diagram／terminal | width／heightまたはaspect-ratioを予約しCLSを防ぐ。altを持ち、図解内textはDOM text | source選択、alt、broken image、CLS | approved contract |

`UI-001`はhero内ではvisualを妨げない最小限のnavigationとして表示し、Aboutが近づくとcompactなsticky headerへ移行する。sticky状態では現在地、top／About、Works、GitHubを識別可能にする。page direct access、keyboard focus、`prefers-reduced-motion: reduce`ではtransition完了を待たず利用可能なheaderを表示し、focus順序とDOM上のnavigationを切り替えで重複させない。

初回releaseはbuild済みstatic contentを配信するため、公開pageの正常系にruntime loading／empty stateを設けない。必須profile、4 Works、必須画像、ID、表示順の欠落はbuild時validationで失敗させる。optionalなGitHub／live linkは値がない場合にlink要素ごとrenderせず、空linkやdisabled linkを出さない。画像取得失敗時もtext情報と外部linkは利用でき、予約済み領域でlayout shiftを起こさない。

## 10. Verification strategy

品質gateとtest layerは確定済みで、exact package versionと実行scriptはfoundationで互換性を確認して固定する。

### 10.1 Test layers

| layer | 保証するもの | 対象外 | command / environment |
| --- | --- | --- | --- |
| static | format、lint、framework／TypeScript、content schema、link／asset contract | browser behavior | framework選定後にtypecheck／lint／format／content validationをfoundationでscript化 |
| unit | data mapping、order／ID uniqueness、link visibility、motion policy等のpure logic | real browser layout | Vitest、Node environment |
| interaction | component単位のkeyboard／pointer、role、focus、navigation state、reduced motion | page間journey、3 engine互換性 | Storybook storyの`play`関数をVitest addon＋Playwright Chromiumで実行 |
| integration | build済みroute、metadata、asset、404、security header、content→UI境界 | production service account | production buildをlocal previewで検証 |
| E2E | 主要journeyとbrowser compatibility | exhaustive edge cases | Playwright Chromium／Firefox／WebKit、Mobile Chrome／Mobile Safari。代表実機を補完 |
| accessibility | 自動検出可能なWCAG違反、keyboard、focus、screen reader理解 | visual／認知上の全問題 | `@axe-core/playwright`とmanual review。自動scanだけでWCAG適合を主張しない |
| performance | Lighthouse、TBT、LCP、CLS、lab INP、asset／JavaScript予算 | 実trafficのfield保証 | Lighthouse CIを3回、test session限定`web-vitals`を5 session。`QR-002`の固定条件に従う |
| visual/manual | visual、content、brand、responsive、実機特性 | 自動判定可能な挙動 | owner review、screenshot差分、代表実機確認 |

### 10.2 Standard commands

| intent | command | CIでも同一か | 備考 |
| --- | --- | --- | --- |
| harness check | `python3 scripts/check_harness.py --mode project` | yes | 現時点の統合check |
| harness unit test | `python3 -m unittest scripts/test_check_harness.py` | yes | project modeの進行gateを回帰検証 |
| install | `npm ci` | yes | `.node-version`、`package-lock.json`と一致しないinstallを失敗させる |
| develop | `npm run dev`（foundationで定義） | no | Astro development server |
| Storybook | `npm run storybook`（foundationで定義） | no | isolated component review |
| static check | `npm run check`（foundationで定義） | yes | format、lint、Astro／TypeScript、content schemaを集約する |
| unit／Storybook interaction | `npm test`（foundationで定義） | yes | VitestとStorybook Vitest addonを集約する |
| browser | `npm run test:e2e`（foundationで定義） | yes | 3 engine、mobile、keyboard、JavaScript無効、reduced motionを保証する |
| performance | `npm run performance`（foundationで定義） | CI／local同条件 | Lighthouseとlab INPの計測contractを維持する |
| build | `npm run build`（foundationで定義） | yes | Cloudflareへ渡すstatic `dist/`を生成する |
| integrated check | `npm run check:all`（foundationで定義） | yes | static、unit、Storybook、build、browser、performanceをriskに応じて集約する |

### 10.3 Review policy

- 実装・設定・仕様変更は機械検証後かつ完了前に独立エージェントレビューを通す。
- visual、copy、business rule、legal、cost、external state、release acceptanceはowner判断を残す。
- commit、code comment、PR、documentationは日本語とし、commentは必要なwhyだけを書く。

## 11. Delivery and operations

| environment | purpose | source / branch | data / service boundary | deploy trigger | approval |
| --- | --- | --- | --- | --- | --- |
| local | 開発と検証 | working tree | 外部serviceは原則fixture | manual | none |
| preview/staging | owner reviewとrelease候補検証 | `main`以外のbranch／PR | static `dist/`、runtime secret／production dataなし。indexing禁止をrelease前に検証 | pushでWorkers Builds Previewを自動更新。外部接続設定は別承認後 | taskごと |
| production | 公開portfolio | `main` | static `dist/`、承認済みpublic content、analytics／runtime secret／管理画面／DBなし | required check済みPRを`main`へmerge後、Workers Buildsが自動build／deploy。接続設定と初回deployは別承認後 | merge／release時にowner |

現行Netlify URLはdevelopment／Preview中に変更しない。Cloudflare production候補のsmoke、rollback rehearsal、canonical確認が完了するまで既存Netlify deploymentを現行公開版として保持する。release taskでpublication URLを確定し、旧Netlify URLのredirect、archive／noindex、停止のいずれかと保持期間をservice設定のread-only確認後にowner承認する。Cloudflare cutover後の通常復旧はWorkers version rollbackを使い、Netlifyは明示的に保持されている期間だけstaleな緊急fallbackとして扱う。

### Release checklist

- [ ] 対象version／commitと成果物が一致する
- [ ] 環境変数、外部service、domain、DNSを確認する
- [ ] rollback方法と権限を確認する
- [ ] 主要journey、accessibility、performance、security gateが成功する
- [ ] 公開後smoke testと観測期間を決める

### Rollback and recovery

Workers Buildsのbuild／test／deploy失敗時はactive productionを変更しない。公開後に問題が見つかった場合はCloudflare dashboardまたはWranglerから直前正常versionへrollbackし、smoke test後に通常の自動deployを再開する。Free build 3,000分／月を使い切った場合は新規releaseを停止して既存productionを維持し、local `npm ci`／`npm run build`後のdirect deploy、または同じ`dist/`を配信できるGitHub Pages等への移行を復旧経路とする。

Cloudflareは100% deployとrollbackでも数秒の伝播中にHTMLとassetのversion skewが起こり得る。foundationではproduction artifactを使ってcritical CSS／scriptのinline化または旧assetを保持するbridge releaseを比較し、通常deployとrollbackの両方向で404を避けるrelease contractをtestする。全拠点への伝播完了を機械的に証明できない短時間のresidual riskはrelease evidenceへ明記する。

### GitHub repository settings

- remoteは`origin`（`fuuta0201/satofuta_portfolio`）を維持する。
- merge済みbranchの自動削除状態は未確認。外部操作は別承認後に行う。

## 12. Roadmap and task ledger

### 12.1 Phases

| Phase | 目的 | Exit criteria | 状態 |
| --- | --- | --- | --- |
| P0 | ハーネス導入とproject初期化 | project mode、独立review、正本初期化 | done |
| P1 | product discovery | users、journeys、content、移行対象、成功条件のowner承認 | done |
| P2 | technology／architecture | design要件に基づくstack、hosting、boundaries、spikeの承認 | done |
| P3 | experience／design system | IA、visual direction、motion／interaction、component contractの承認 | done |
| P4 | foundation／implementation | development、tests、previewとvertical slicesの成立 | ready |
| P5 | system verification／release | 品質gate、rollback、owner release承認 | planned |

### 12.2 Dependency order

`T-001` → `T-002` → `T-004`（experience design）→ `T-003`（technology再開）→ `T-005`（application foundation）→ implementation → release

### 12.3 Tasks

| ID | Phase | Task | File | Status | Owner review |
| --- | --- | --- | --- | --- | --- |
| T-001 | P0 | ハーネス導入とプロジェクト初期化 | `docs/tasks/T-001-project-initialization.md` | done | required |
| T-002 | P1 | 要件と移行対象を確定する | `docs/tasks/T-002-product-discovery.md` | done | required |
| T-003 | P2 | 技術スタックと公開基盤を選定する | `docs/tasks/T-003-technology-selection.md` | done | required |
| T-004 | P3 | 情報設計とvisual directionを確定する | `docs/tasks/T-004-experience-design.md` | done | required |
| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_progress | required |

## 13. Decision log

| ID | scope | 決定 | 理由 | 日付 | 状態 |
| --- | --- | --- | --- | --- | --- |
| ADR-001 | project | `feature/site-renewal`で既存application codeを撤去し、ハーネスから全面刷新を開始する | ownerが旧実装を継続しない方針を明示した | 2026-11-18 | approved |
| ADR-002 | project | 技術スタックとhostingは要件確定後に比較する | Astro／Netlifyの継続を既成事実にしないため | 2026-11-18 | approved |
| ADR-003 | project | `refactor/renewal`はコードを流用せず初期viewport構成だけを探索入力にする | ownerが一部構成のみ参考にする方針を示した | 2026-11-18 | approved |
| ADR-004 | project | access analyticsを導入せず、hostingは無料枠で運用する | privacy、performance、個人運用の費用制約を優先するため | 2026-11-19 | approved |
| ADR-005 | project | Astro／Cloudflareを採用するproposal | ownerとの対話前に具体化しすぎたため採用しない。比較資料だけ保持する | 2026-11-19 | withdrawn |
| ADR-006 | project | Markdown＋TypeScriptを採用するproposal | content分離contractは維持するが形式はframeworkと将来authoring案を踏まえて再選定する | 2026-11-19 | withdrawn |
| ADR-007 | project | native CSS＋Motionを採用するproposal | visual／motion要件を先に決めてからstylingとanimation手段を選ぶ | 2026-11-19 | withdrawn |
| ADR-008 | project | Cloudflare Workers Static Assetsをprimary hostingとするproposal | Void／Cloudflare、Vercel／Next.js等をdesign後に再比較する | 2026-11-19 | withdrawn |
| ADR-009 | project | experience designをtechnology selectionより先に行い、必要なroute、motion、interactionからframeworkとhostingを選ぶ | 見た目と探索体験が作品価値の中心で、技術を先に固定すると要件を逆算するため | 2026-11-19 | approved |
| ADR-010 | project | 初回releaseは公開ポートフォリオを優先し、Works管理画面とDBは後続候補にする | 投稿頻度が低く静的再buildで足り、まずvisualを完成させる優先度が高いため | 2026-11-19 | approved |
| ADR-011 | experience | `/`内の`/#about`と`/works`一覧で構成し、作品detail routeを設けないC「Kinetic Archive」を採用する | ポートフォリオ自体を制作物として巡回できる一方、個人開発紹介に過剰な詳細階層を避けられるため | 2026-11-21 | approved |
| ADR-012 | architecture | 初回releaseは全pageをbuild時に生成するstatic-firstとし、server runtime、API、DB、認証を持たせない | 公開portfolioのrouteとcontentは静的生成で成立し、将来の管理画面を初回releaseへ持ち込まないため | 2026-11-21 | approved |
| ADR-013 | architecture | 初回releaseのapplication frameworkにAstroを採用する | static prerender、client JavaScriptの局所化、schema付きlocal contentが承認済みexperience／performance要件へ直接適合し、Next.jsやVoidのfull-stack layerを初回releaseへ持ち込まずに済むため | 2026-11-21 | approved |
| ADR-014 | data | About、Works、外部profile等の公開contentをJSONへ分離し、Astro Content Collectionsのschemaで検証する | 初回releaseにはrich textやdetail pageがなく、ownerがsource codeから更新しやすい単純な構造化形式で十分なため | 2026-11-21 | approved |
| ADR-015 | frontend | stylingはnative CSS、motionはCSS／Web Animations APIをbaselineとし、Motionは不足が立証された場合だけ追加する | 承認済みvisualとHero interactionを標準Web機能で表現でき、client dependencyとJavaScript budgetを抑えながら実装自体を作品として示せるため | 2026-11-21 | approved |
| ADR-016 | quality | StorybookとStorybook interaction testを採用し、Playwright E2Eと責務を分ける | 制作物であるUI componentをisolated stateで確認・共有し、component interactionとpage全体のcross-browser journeyを異なるtest layerで保証するため | 2026-11-22 | approved |
| ADR-017 | frontend | 初回releaseはReact／Vue等を導入せず、Astro componentと標準client scriptでUIを実装する | 承認済みinteractionは局所的でUI frameworkのstate modelを必要とせず、client JavaScriptと抽象を最小化できるため | 2026-11-22 | approved |
| ADR-018 | toolchain | Node.js 26.13.1 LTSを`.node-version`で固定し、npm、`package-lock.json`、`npm ci`を使用する | fnmでlocal runtimeを再現でき、単一packageでは追加package managerなしにlockfileとclean install contractを持てるため | 2026-11-22 | approved |
| ADR-019 | quality | static check、Vitest、Storybook interaction test、Playwright E2E、axe、Lighthouse CIをtest toolchainとして採用する | content／logic、isolated component、cross-browser journey、accessibility、performanceを責務別の最小test layerで保証するため | 2026-11-22 | approved |
| ADR-020 | delivery | Cloudflare Workers Static Assets＋Workers Buildsを初回releaseのhosting／build基盤に採用する | static request無料・無制限、Free build 3,000分／月、branch Preview、直近100 versionsへのrollbackを満たし、static `dist/`の移植性も保てるため | 2026-11-22 | approved |
| ADR-021 | delivery | `main`以外はWorkers Previewを自動更新し、required check済みPRを`main`へmergeした後にproductionを自動deployする | branchでreview可能なartifactを確認し、mergeをproduction変更の明確なgateにしながら手動deploy忘れを防ぐため | 2026-11-22 | approved |

## 14. Open questions and risks

| ID | 種別 | 内容 | owner | 解除条件／対応 |
| --- | --- | --- | --- | --- |
| R-001 | risk | 全削除により有用なcontentやassetを見落とす | Codex／owner | Git履歴のinventoryから承認済み項目を再取得する |
| R-002 | risk | 見た目や技術の探索が目的・contentより先行する | Codex／owner | 採用技術を`FR-*`／`QR-*`へtraceし、experience designを別taskで承認する |
| R-003 | risk | visual要件なしでframework／hostingを先に固定し、体験を技術都合へ合わせる | Codex／owner | T-004を先行し、承認済みroute、motion、interactionからT-003の評価軸を更新する |
| R-004 | risk | 将来の管理画面構想を初回releaseへ持ち込み、公開portfolioの完成が遅れる | Codex／owner | 管理画面、DB、session、monorepoを別taskに隔離し、初回releaseのacceptance criterionに含めない |
| R-005 | open decision | 現行Netlify URLからCloudflareへのpublication URL、canonical、redirect／archive、保持期間が未決定 | Codex／owner | release taskでNetlify service設定をread-only確認し、Cloudflare production smoke／rollback後、外部変更前にcutover planをowner承認する |

## 15. Task evidence and handoff

taskのcommand結果、review、handoffは各task fileだけに記録する。この節には重複する実行logを置かない。

## 16. Supplementary document registry

| path | owner | 分離理由 | 更新契機 |
| --- | --- | --- | --- |
| `design/prototypes/t004-visual-directions/` | `T-004` | framework選定前にvisual、responsive、motionの複数案を比較する破棄可能なstatic prototype | ownerのvisual案選択、interaction修正、T-004完了時の保持／削除判断 |
