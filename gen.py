#!/usr/bin/env python3
"""生成各 App 的隐私政策页和支持页（三语同页）。
用法：python3 gen.py   → 生成 <app>/privacy/index.html、<app>/index.html、index.html
新 App：在 APPS 里加一项，再运行。"""
import html, os

EMAIL = "weifan2026@icloud.com"
UPDATED = {"en": "Last updated: 16 November 2026", "ja": "最終更新日：2026年11月16日", "zh": "最后更新：2026年11月16日"}
LANGS = [("en", "English"), ("ja", "日本語"), ("zh", "简体中文")]

APPS = {
    "oshirase": {
        "name": {"en": "Paper to Plan", "ja": "おしらせ箱", "zh": "通知收纳"},
        "desc": {
            "en": "Snap a school notice, letter or bill and turn its dates, deadlines and items into calendar events and reminders. Works fully offline.",
            "ja": "学校のおしらせや手紙、請求書を撮るだけで、日付・締め切り・持ち物をカレンダーとリマインダーに。すべてオフラインで動きます。",
            "zh": "拍一张学校通知、信件或账单，把日期、截止日和要带的东西加进日历和提醒事项。全程离线。",
        },
        "uses": {
            "en": [
                "<b>Camera and photos</b>: images you take or choose are read on your iPhone to find dates, deadlines and amounts. They are never uploaded.",
                "<b>Calendar and Reminders</b>: used only to add the events and reminders you confirm. Your existing calendar events are not read. Items you add are then managed in those apps.",
                "<b>Text recognition and summaries</b>: done on your iPhone with Apple's Vision framework and Apple Intelligence on-device model. No internet connection is needed.",
            ],
            "ja": [
                "<b>カメラと写真</b>：撮影・選択した画像は iPhone 上で読み取り、日付・締め切り・金額を見つけます。アップロードはしません。",
                "<b>カレンダーとリマインダー</b>：あなたが確認した予定とリマインダーを追加するためだけに使います。既存の予定は読み取りません。追加した項目はそれぞれのアプリで管理されます。",
                "<b>文字の読み取りと要約</b>：Apple の Vision フレームワークと Apple Intelligence の端末内モデルで、iPhone 上で行います。インターネット接続は必要ありません。",
            ],
            "zh": [
                "<b>相机和照片</b>：你拍摄或选择的图片只在 iPhone 上识别日期、截止日和金额，不会上传。",
                "<b>日历和提醒事项</b>：只用来添加你确认过的日程和提醒，不读取你已有的日程。添加后的条目由日历和提醒事项 App 管理。",
                "<b>文字识别和摘要</b>：用 Apple 的 Vision 框架和 Apple Intelligence 端侧模型在 iPhone 上完成，不需要联网。",
            ],
        },
    },
    "sonae": {
        "name": {"en": "Use By", "ja": "そなえ帳", "zh": "备蓄账本"},
        "desc": {
            "en": "Track your emergency supplies and food with their use-by dates, get reminded before they expire, and see how many days your stock would last.",
            "ja": "備蓄品や食品を期限とあわせて記録し、期限前にお知らせ。家族の人数から何日分そなえているかもわかります。",
            "zh": "记录备蓄品和食品及其期限，到期前提醒，并按家庭人数算出能撑几天。",
        },
        "uses": {
            "en": [
                "<b>Camera</b>: photos of product labels are read on your iPhone to fill in the name and date. They are never uploaded.",
                "<b>Notifications</b>: expiry reminders are scheduled on your iPhone. No data is sent anywhere.",
            ],
            "ja": [
                "<b>カメラ</b>：商品ラベルの写真は iPhone 上で読み取り、品名と期限を入力します。アップロードはしません。",
                "<b>通知</b>：期限のお知らせは iPhone の中で設定され、外部には何も送信しません。",
            ],
            "zh": [
                "<b>相机</b>：商品标签的照片只在 iPhone 上识别名称和期限，不会上传。",
                "<b>通知</b>：到期提醒在 iPhone 本机设置，不向外发送任何数据。",
            ],
        },
    },
    "hitokoto": {
        "name": {"en": "Say It Coach", "ja": "ひとこと会話", "zh": "一句口语"},
        "desc": {
            "en": "Practise speaking English and Japanese with short everyday phrases, pronunciation feedback and on-device AI conversations.",
            "ja": "日常のひとことで英語・日本語を話す練習。発音のフィードバックと、端末上の AI との会話練習ができます。",
            "zh": "用日常短句练习说英语和日语，提供发音反馈和端侧 AI 对话练习。",
        },
        "uses": {
            "en": [
                "<b>Microphone and speech recognition</b>: your voice is transcribed on your iPhone to check your pronunciation. Recordings are not saved or uploaded.",
                "<b>AI conversations</b>: run on your iPhone with Apple's on-device model. Your messages never leave the device.",
            ],
            "ja": [
                "<b>マイクと音声認識</b>：あなたの声は iPhone 上で文字にして、発音をチェックします。録音は保存もアップロードもしません。",
                "<b>AI との会話</b>：Apple の端末内モデルで iPhone 上で動きます。会話の内容が端末の外に出ることはありません。",
            ],
            "zh": [
                "<b>麦克风和语音识别</b>：你的声音只在 iPhone 上转成文字来检查发音，录音不会保存也不会上传。",
                "<b>AI 对话</b>：使用 Apple 的端侧模型在 iPhone 上运行，对话内容不会离开设备。",
            ],
        },
    },
    "gamemannaka": {
        "name": {"en": "Kanji Center", "ja": "熟語のまんなか", "zh": "熟语填心"},
        "desc": {
            "en": "A daily kanji puzzle: find the one character that completes four Japanese words around it. Five new puzzles every day, plus stages graded from early elementary school to the full jōyō list.",
            "ja": "まんなかの一字を当てて、上下左右の4つの熟語を完成させる漢字パズル。毎日5問の新しい問題と、小学校低学年から常用漢字までの学年別ステージ。",
            "zh": "猜出中间那一个汉字，让上下左右组成 4 个日语熟语。每天 5 道新题，另有从小学低年级到常用汉字的分级关卡。",
        },
        "uses": {
            "en": [
                "<b>Reading words aloud</b>: uses the Japanese voice built into your iPhone. Nothing is sent over the internet.",
                "<b>Dictionary</b>: the word lookup button opens the dictionary built into iOS.",
                "<b>Progress</b>: your solved puzzles, streak and settings are saved only on your iPhone.",
            ],
            "ja": [
                "<b>読み上げ</b>：iPhone に内蔵された日本語の音声を使います。インターネットには何も送信しません。",
                "<b>辞書</b>：辞書ボタンは iOS に内蔵された辞書を開きます。",
                "<b>進み具合</b>：解いた問題、連続日数、設定は iPhone の中だけに保存されます。",
            ],
            "zh": [
                "<b>朗读</b>：使用 iPhone 内置的日语语音，不会通过网络发送任何内容。",
                "<b>词典</b>：查词按钮打开的是 iOS 内置词典。",
                "<b>进度</b>：已解的题目、连续天数和设置只保存在你的 iPhone 上。",
            ],
        },
    },
    "wrenchcheck": {
        "name": {"en": "WrenchCheck", "ja": "WrenchCheck", "zh": "WrenchCheck"},
        "updated": {"en": "Last updated: 28 November 2026", "ja": "最終更新日：2026年11月28日", "zh": "最后更新：2026年11月28日"},
        "desc": {
            "en": "Understand car warning lights, appliance error codes and unusual noises, check repair quotes line by line, and keep your vehicles and home appliances in one place.",
            "ja": "車の警告灯や家電のエラー表示、気になる異音から考えられる原因を調べ、修理見積りの妥当性を項目ごとに確認できるアプリです。マイカー・家電の整備履歴や保証期限もまとめて管理できます。",
            "zh": "帮你看懂汽车故障灯、家电报错码和各种异响，逐项核对维修报价单并生成礼貌沟通话术，同时集中管理车辆与大家电的维保记录与保修提醒。",
        },
        "summary": {
            "en": "{app} requires no account, contains no ads and does not track you across apps or websites. Your vehicle and appliance records stay on your iPhone. Only when you tap Diagnose or Check Quote—and only after you agree on the consent screen—are the photo, audio clip, model details or quote text you submit sent through our secure server to Google Gemini AI to generate your result.",
            "ja": "{app}はアカウント登録不要で、広告や他社アプリ・Webサイトをまたぐトラッキングはありません。マイカー・家電の記録はiPhone内に保存されます。故障診断や修理見積りチェックを実行し、事前の同意画面でご承諾いただいた場合のみ、送信した写真・録音・型番・見積り内容が当社の安全なサーバーを経由してGoogle Gemini AIへ送信されます。これらのデータは結果の作成にのみ使用されます。",
            "zh": "{app} 无需注册账号，不含广告，也不进行跨 App 或跨网站追踪。你的车家档案和维保记录均保存在 iPhone 本机。只有当你主动发起故障排查或报价核查、并在知情同意页明确同意后，你提交的照片、录音、车型型号或报价单文字才会经由我们的安全服务器交由 Google Gemini AI 处理，且仅用于生成本次结果。",
        },
        "uses": {
            "en": [
                "<b>Camera and photo library</b>: used only to capture or pick dashboard warning lights, appliance displays or repair quotes that you choose to submit for AI analysis.",
                "<b>Microphone</b>: used only when you record up to 10 seconds of a vehicle or appliance noise for AI diagnosis. Nothing is recorded in the background.",
                "<b>Cloud AI processing (Google Gemini)</b>: submitted photos, audio clips, error codes and quote text are transmitted over HTTPS via our server (Cloudflare Workers) to Google Gemini solely to produce your result. They are not used for advertising or linked to your identity. You can revoke AI upload consent at any time in Settings.",
                "<b>Anonymous device identifier</b>: a random, non-tracking device ID (not IDFA) is generated locally solely to count your 3 free AI checks per month.",
                "<b>Notifications</b>: optional local notifications scheduled on your iPhone 30 days before a recorded warranty expires.",
            ],
            "ja": [
                "<b>カメラ・写真ライブラリ</b>：故障診断や修理見積りチェックのために、ご自身で選択・撮影した警告灯・表示部・見積書の画像のみを使用します。",
                "<b>マイク</b>：異音診断のために最大10秒間の音声を録音するときのみ使用します。バックグラウンドで録音することはありません。",
                "<b>クラウドAI処理（Google Gemini）</b>：送信された写真・録音・型番・エラーコード・見積り内容は、結果の作成のみを目的として当社の安全なサーバー（Cloudflare Workers）経由でGoogle Gemini AIへHTTPS送信されます。広告目的での利用や個人との紐付けは行いません。設定画面からいつでもAIデータ送信の同意を取り消せます。",
                "<b>匿名デバイスID</b>：毎月の無料回数（月3回）をカウントするためだけに端末内でランダム生成されるID（IDFAではありません）を使用します。個人特定や追跡には使いません。",
                "<b>通知</b>：登録した保証期限の30日前に、iPhone内のローカル通知でお知らせします。",
            ],
            "zh": [
                "<b>相机与相册</b>：仅用于拍摄或选取你主动提交的仪表盘故障灯、家电显示屏或维修报价单照片。",
                "<b>麦克风</b>：仅在你主动录制最长 10 秒异响用于排查时使用，不会在后台录音。",
                "<b>云端 AI 处理（Google Gemini）</b>：你提交的照片、录音、型号故障码及报价单文字会通过 HTTPS 经我们的服务器（Cloudflare Workers）交由 Google Gemini 处理，仅用于生成本次排查或核价结果，不用于广告也不关联真实身份。你随时可在 App「设置」中撤销上传授权。",
                "<b>匿名设备标识</b>：仅在 App 内随机生成非追踪用的匿名设备 ID（非 IDFA），用于统计每月 3 次免费额度。",
                "<b>本地通知</b>：可选功能，在你设定的保修到期日前 30 天于本机触发提醒。",
            ],
        },
        "purchase": {
            "en": "WrenchCheck offers 3 free AI checks per month and an optional auto-renewing subscription (WrenchCheck Pro, annual with a 7-day free trial or weekly) processed by Apple through the App Store. We never receive your payment details or Apple Account information. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period in your Apple Account settings.",
            "ja": "WrenchCheckは毎月3回まで無料でAI診断・見積りチェックを利用できます。回数無制限の自動更新サブスクリプション（WrenchCheck Pro：7日間無料トライアル付き年額プラン／週額プラン）の決済はApp Storeを通じてAppleが処理します。支払い情報やApple Accountの情報を当社が受け取ることはありません。期間終了の24時間前までに解約しない限り自動更新され、設定アプリのApple Accountからいつでも管理・解約できます。",
            "zh": "WrenchCheck 每月提供 3 次免费 AI 排查或核价，另提供可选的自动续期订阅（WrenchCheck Pro，含 7 天免费试用的年度方案或周度方案），由 Apple 通过 App Store 处理。我们不会获取你的付款信息或 Apple 账户信息。除非在当前周期结束前至少 24 小时取消，订阅将自动续期，你可随时在 Apple 账户设置中管理或取消。",
        },
        "delete": {
            "en": "Your garage vehicles, appliances, maintenance logs and diagnosis history are stored locally on your iPhone; deleting the app removes all local records. We do not store user accounts or keep copies of your uploaded photos, audio clips or quotes after generating your result.",
            "ja": "マイカー・家電の情報、整備履歴、診断履歴はiPhone内に保存され、アプリを削除するとすべて消去されます。当社サーバーにアカウント情報や送信済みの写真・録音・見積書を保存し続けることはありません。",
            "zh": "你的车家档案、维保记录和历史排查结果均保存在 iPhone 本机，删除 App 即全部清除。我们的服务器不保存用户账号，也不会在生成结果后留存你上传的照片、录音或报价单。",
        },
        "kids": {
            "en": "WrenchCheck is intended for general vehicle and home maintenance guidance and does not knowingly collect personal information from children.",
            "ja": "本アプリは一般的な車・家電の点検や見積り確認の参考情報を提供するものであり、お子さまの個人情報を意図的に収集することはありません。",
            "zh": "本 App 面向日常车辆与家电维护参考，不会故意收集儿童的个人信息。",
        },
        "safety_h": {"en": "Safety notice", "ja": "安全上のご注意", "zh": "安全提示"},
        "safety": {
            "en": "WrenchCheck provides general informational guidance only and does not replace an inspection by a qualified mechanic or technician. If you notice smoke, a burning smell, fluid leaks or a flashing warning light, stop using the vehicle or appliance immediately and contact a professional.",
            "ja": "本アプリの診断結果および見積りチェックは一般的な参考情報であり、専門業者による点検に代わるものではありません。異臭・発煙・液漏れ・警告灯の点滅がある場合は直ちに使用を中止し、専門業者へご連絡ください。",
            "zh": "WrenchCheck 提供的排查建议与核价参考仅供一般性参考，不能替代持证技师的专业现场检修。如出现焦味、冒烟、漏液或故障灯闪烁，请立即停止使用并联系专业维修人员。",
        },
        "faq": {
            "en": [
                ("I subscribed to WrenchCheck Pro, but my limit did not unlock.", "Open Settings in WrenchCheck and tap Restore Purchases while signed in with the same Apple Account you used to subscribe."),
                ("How do I cancel or manage my subscription?", "Open the iPhone Settings app, tap your Apple Account, then tap Subscriptions and select WrenchCheck."),
                ("How do I turn off AI data sharing?", "Open Settings inside WrenchCheck to review or revoke your AI processing consent at any time."),
                ("Will I lose my garage records if I switch iPhones?", "Your garage assets and logs are stored on your iPhone. Transferring via iCloud or encrypted computer backup preserves them."),
            ],
            "ja": [
                ("WrenchCheck Proに登録したのに制限が解除されない", "アプリ内の「設定」を開き、「購入を復元」をタップしてください。購入時と同じApple Accountでサインインしているかご確認ください。"),
                ("サブスクリプションの解約・変更方法", "iPhoneの「設定」アプリ＞「Apple Account」＞「サブスクリプション」からWrenchCheckを選択して管理・解約できます。"),
                ("AIデータ送信の同意を取り消すには", "アプリ内の「設定」画面からいつでもAIデータ送信の同意を取り消せます。"),
                ("機種変更するとマイカー・家電の記録は消えますか？", "記録はiPhone内に保存されています。iCloudまたはパソコンの暗号化バックアップから新しいiPhoneへ移行すると引き継げます。"),
            ],
            "zh": [
                ("已经订阅了 WrenchCheck Pro，但还是提示次数受限。", "请在 WrenchCheck 的“设置”中点击“恢复购买”，并确认当前登录的是订阅时使用的同一个 Apple 账户。"),
                ("如何取消或管理订阅？", "打开 iPhone“设置”→ 点击顶部 Apple 账户 →“订阅”，找到 WrenchCheck 即可管理或取消。"),
                ("如何关闭或撤销 AI 数据上传授权？", "随时可以在 WrenchCheck 的“设置”页查看并撤销 AI 处理授权。"),
                ("换手机后车家档案会丢失吗？", "档案与维保记录保存在 iPhone 本机，通过 iCloud 或电脑加密备份迁移到新 iPhone 即可保留。"),
            ],
        },
    },
    "spokebill": {
        "name": {"en": "SpokeBill", "ja": "SpokeBill", "zh": "SpokeBill"},
        "updated": {"en": "Last updated: 28 November 2026", "ja": "最終更新日：2026年11月28日", "zh": "最后更新：2026年11月28日"},
        "desc": {
            "en": "Describe a job for 20 seconds on site and get a clean, itemised estimate or invoice, or snap a handwritten note. Export PDFs and share a web approval link so clients can confirm in any browser.",
            "ja": "現場で20秒ほど話すだけで、見積書・請求書の明細を自動で作成できるアプリです。手書きメモの写真やテキスト入力にも対応します。PDFの書き出しから取引先向けのWeb承認リンク発行まで行えます。",
            "zh": "在现场说 20 秒即可自动生成带明细的报价单或发票，也支持拍摄手写草稿或文字输入。一键导出专业 PDF，并可生成网页确认链接供客户在浏览器中确认。",
        },
        "summary": {
            "en": "{app} requires no account, contains no ads and does not track you across apps or websites. Your estimates, invoices, client list and business profile (company name, logo, tax registration number and bank details) are stored locally on your iPhone. Only when you use AI drafting—and only after you agree on the consent screen—are your submitted voice clip, photo or notes sent through our managed server to Google Gemini AI to draft your document. Only when you tap Create Approval Link are the document title, client name, business details, line items and totals stored temporarily on our server to display the client approval page.",
            "ja": "{app}はアカウント登録は不要で、広告や他社アプリ・Webサイトをまたぐトラッキングはありません。作成した見積書・請求書、取引先情報、事業者情報（社名・ロゴ・適格請求書発行事業者登録番号・振込先）はすべてiPhone内に保存されます。AIによる書類作成では、事前の同意画面で承諾した場合のみ、音声・写真・補足メモを当社が管理するサーバーを経由してGoogle Gemini AIへ送信します。また、Web承認リンクを発行した場合のみ、その書類のタイトル・取引先名・事業者名・登録番号・明細・金額が承認ページ表示のために当社サーバーへ一時保存されます。",
            "zh": "{app} 无需注册账号，不含广告，也不进行跨 App 或跨网站追踪。你的报价单、发票、客户列表和企业抬头（名称、Logo、税号与收款信息）均保存在 iPhone 本机。只有当你使用 AI 开单并在知情同意页明确同意后，你提交的语音、照片或补充说明才会经由我们管理的服务器发送至 Google Gemini AI 用于生成单据草稿。只有当你主动点击“生成确认链接”时，该单据的标题、客户名、抬头、税号、明细和金额才会临时保存在我们的服务器上以展示客户确认网页。",
        },
        "uses": {
            "en": [
                "<b>Microphone</b>: used only while you actively record a voice note to draft an estimate or invoice. Nothing is recorded in the background.",
                "<b>Camera and photo library</b>: used only to capture or pick handwritten notes or receipts for drafting, and to select your business logo for PDFs.",
                "<b>Cloud AI processing (Google Gemini)</b>: submitted voice clips, photos and notes are sent over HTTPS via our managed server (Cloudflare Workers) to Google Gemini solely to draft your document. They are never used for advertising, linked to your identity or used to train third-party AI models. You can revoke AI consent anytime in the Clients tab.",
                "<b>Web approval links</b>: only when you tap Create Approval Link are the document title, client name, business name, tax registration number, line items and totals stored on our server (Cloudflare Workers KV) for up to 90 days so your client can view the quote and confirm by entering their name in a browser. Original voice recordings and photos are never included. This is a simple web confirmation record and not a statutory digital signature.",
                "<b>Anonymous device identifier</b>: a random, non-tracking device ID (not IDFA) is generated locally solely to count your 3 free AI drafts per month.",
            ],
            "ja": [
                "<b>マイク</b>：音声から見積書・請求書の下書きを作成するため、録音ボタンを押している間のみ使用します。バックグラウンドで録音することはありません。",
                "<b>カメラ・写真ライブラリ</b>：手書きメモや伝票から明細を読み取るための撮影・選択、およびPDFに掲載する社名ロゴ画像の選択にのみ使用します。",
                "<b>クラウドAI処理（Google Gemini）</b>：音声・写真・補足メモは、書類の下書き作成のみを目的として、当社が管理するサーバー（Cloudflare Workers）を経由してGoogle Gemini AIへHTTPSで送信します。広告目的や第三者のAIモデルの学習には使用せず、個人とひもづけることもありません。アプリ内の「取引先」タブからいつでも「クラウドAIへの送信」の同意を取り消せます。",
                "<b>Web承認リンク</b>：「承認リンクを発行」をタップした場合のみ、該当書類のタイトル・取引先名・事業者名・登録番号・明細・金額を当社サーバー（Cloudflare Workers KV）に最大90日間保存し、取引先がブラウザから内容を確認し、名前を入力して承認できます。元の録音音声や手書き写真は送信・保存しません。なお、本機能はWeb上で確認を記録する簡易な機能であり、公的な証明力を持つものではありません。",
                "<b>匿名デバイスID</b>：毎月の無料回数（3回）をカウントするためだけに端末内でランダムに生成されるID（IDFAではありません）を使用します。個人特定や追跡には使いません。",
            ],
            "zh": [
                "<b>麦克风</b>：仅在你主动按下录音键口述单据内容时使用，不会在后台录音。",
                "<b>相机与相册</b>：仅用于拍摄或选取手写草稿、单据照片以识别明细，以及选择用于 PDF 的企业 Logo 图片。",
                "<b>云端 AI 处理（Google Gemini）</b>：你提交的语音、照片和补充说明仅用于生成单据草稿，会经由我们管理的服务器（Cloudflare Workers）通过 HTTPS 发送给 Google Gemini AI 处理，不用于广告、不关联真实身份，也不用于第三方 AI 模型训练。你随时可在 App 内「客户与设置」页撤销授权。",
                "<b>客户网页确认链接</b>：仅当你主动点击“生成确认链接”时，该单据的标题、客户名、企业名称、税号、明细和金额会在我们的服务器（Cloudflare Workers KV）上最多保留 90 天，供客户在浏览器中查看内容并输入姓名确认。原始录音与手写照片不会被包含或保存。该功能仅为网页简易确认记录，不具法定电子签名效力。",
                "<b>匿名设备标识</b>：仅在 App 内随机生成非追踪用的匿名设备 ID（非 IDFA），用于统计每月 3 次免费 AI 开单额度。",
            ],
        },
        "purchase": {
            "en": "Manual drafting, PDF export and client management are free. Cloud AI drafting includes 3 free drafts per month, with an optional auto-renewing subscription (SpokeBill Pro: Annual with a 14-day free trial, or Monthly) for unlimited AI drafts. Payments are processed by Apple through the App Store; we never receive your payment details or Apple Account information. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period in iPhone Settings > Apple Account > Subscriptions.",
            "ja": "SpokeBillでは、手入力での書類作成・PDF書き出し・取引先管理を無料で利用できます。AIによる書類作成は毎月3回まで無料で試せるほか、回数無制限で自動更新のサブスクリプション「SpokeBill Pro」も用意しています（14日間の無料トライアル付き年額プラン／月額プラン）。決済はApp Storeを通じてAppleが処理し、支払い情報やApple Accountの情報を当社が受け取ることはありません。現在の期間が終了する24時間前までに解約しない限り、自動更新されます。購入後の管理・解約はiPhoneの「設定」＞Apple Account＞「サブスクリプション」から行えます。",
            "zh": "SpokeBill 的手动建单、PDF 导出和客户管理均免费使用；AI 语音与拍照开单每月提供 3 次免费额度，另提供不限次数的自动续期订阅（SpokeBill Pro：含 14 天免费试用的年度订阅或月度订阅）。费用由 Apple 通过 App Store 结算，我们不会获取你的付款信息或 Apple 账户信息。除非在当前周期结束前至少 24 小时取消，订阅将自动续期，你随时可在 iPhone「设置」＞ Apple 账户 ＞「订阅」中管理或取消。",
        },
        "delete": {
            "en": "Your estimates, invoices, clients and business profile stay on your iPhone; deleting the app removes all local data. We do not store user accounts or keep copies of uploaded voice clips or photos after drafting. Shared web approval link records expire automatically after up to 90 days.",
            "ja": "見積書・請求書、取引先一覧、事業者情報はiPhone内に保存され、アプリを削除するとすべて消去されます。当社サーバーにアカウント情報や送信済みの音声・写真を保存し続けることはありません。発行済みのWeb承認リンクのデータは最大90日で自動的に削除されます。",
            "zh": "你的报价单、发票、客户列表和企业抬头均保存在 iPhone 本机，删除 App 即全部清除。我们的服务器不保存用户账号，也不会在生成草稿后留存你上传的语音或照片。已生成的客户网页确认记录将在最多 90 天后自动过期删除。",
        },
        "kids": {
            "en": "SpokeBill is a business quoting and invoicing tool and does not knowingly collect personal information from children.",
            "ja": "本アプリは業務用の見積書・請求書作成を支援するツールであり、お子さまの個人情報を意図的に収集することはありません。",
            "zh": "本 App 为面向业务场景的报价与开票工具，不会故意收集儿童的个人信息。",
        },
        "safety_h": {"en": "Important notice", "ja": "ご利用上の注意", "zh": "使用提示"},
        "safety": {
            "en": "Always review AI-drafted line items, quantities, unit prices, tax calculations and tax registration numbers before sending a document to a client. Web approval links record a client's name entered in a browser for convenience and do not constitute a legally binding statutory digital signature.",
            "ja": "AIで作成した見積書・請求書の品目・数量・単価・消費税額・登録番号は、送付前に必ず内容をご確認ください。Web承認リンクは、取引先がブラウザ上で名前を入力して確認を記録する機能です。法令に基づく署名の効力や公的な証明力はありません。",
            "zh": "请务必在向客户发送前核对 AI 生成的品目、数量、单价、税额及税号信息。客户网页确认链接仅用于在浏览器中输入姓名记录确认意向，不具备法定电子签名或公证效力。",
        },
        "faq": {
            "en": [
                ("I subscribed to SpokeBill Pro, but my AI draft limit did not unlock.", "Open the Clients tab in SpokeBill and tap Restore Purchases while signed in with the same Apple Account you used to subscribe."),
                ("How do I cancel or manage my subscription?", "Open iPhone Settings > Apple Account > Subscriptions and select SpokeBill."),
                ("How do I revoke cloud AI consent?", "Open the Clients tab in SpokeBill to revoke cloud AI upload consent at any time. Manual document creation and PDF export continue to work without AI."),
                ("Is a web approval link a legally binding digital signature?", "No. It lets your client view the quote in a browser and confirm by entering their name as a convenient record. Use a qualified signing service if a transaction requires a statutory digital signature."),
                ("Will I lose my documents and clients if I switch iPhones?", "Your records are stored on your iPhone. Transferring via iCloud or an encrypted computer backup preserves them."),
            ],
            "ja": [
                ("SpokeBill Proに登録したのに制限が解除されない", "アプリ内の「取引先」タブを開き、「購入を復元」をタップしてください。購入時と同じApple Accountでサインインしているかご確認ください。"),
                ("サブスクリプションの解約・変更方法", "iPhoneの「設定」＞Apple Account＞「サブスクリプション」からSpokeBillを選択して管理・解約できます。"),
                ("「クラウドAIへの送信」の同意を取り消すには", "アプリ内の「取引先」タブにある「クラウドAIへの送信」から、いつでも同意を取り消せます。同意を取り消した後も、手入力での書類作成やPDF書き出しは引き続き利用できます。"),
                ("Web承認リンクに公的な証明力はありますか？", "いいえ。取引先がブラウザで内容を確認し、名前を入力して承認を記録する簡易な確認機能です。法令に基づく効力が必要な取引には、別途、適切な手段をご利用ください。"),
                ("機種変更すると書類や取引先のデータは消えますか？", "データはiPhone内に保存されています。iCloudまたはパソコン上の暗号化されたバックアップから新しいiPhoneへ移行すると引き継げます。"),
            ],
            "zh": [
                ("已经订阅了 SpokeBill Pro，但还是提示次数受限。", "请在 SpokeBill 的「客户与设置」页点击「恢复购买」，并确认当前登录的是订阅时使用的同一个 Apple 账户。"),
                ("如何取消或管理订阅？", "打开 iPhone「设置」＞ Apple 账户 ＞「订阅」，找到 SpokeBill 即可管理或取消。"),
                ("如何撤销云端 AI 上传授权？", "随时可在「客户与设置」页的 AI 授权项撤销同意。撤销后，手动新建单据和 PDF 导出仍可正常使用。"),
                ("客户网页确认链接等同于法定电子签名吗？", "不是。它仅用于让客户在浏览器中查看报价并输入姓名记录确认，如需具有法定效力的电子签章，请另行使用合规电子签约服务。"),
                ("换手机后单据和客户数据会丢失吗？", "数据保存在 iPhone 本机，通过 iCloud 或电脑加密备份迁移到新 iPhone 即可完整保留。"),
            ],
        },
    },
    "pawclear": {
        "name": {"en": "PawClear", "ja": "PawClear", "zh": "PawClear"},
        "updated": {"en": "Last updated: 28 November 2026", "ja": "最終更新日：2026年11月28日", "zh": "最后更新：2026年11月28日"},
        "desc": {
            "en": "Snap a pet food ingredient label, a human food, a houseplant or a vet lab sheet and get clear, plain-language ratings tailored to your pet's allergies, plus a shareable care card for family or pet sitters.",
            "ja": "ペットフードの原材料表示や身近な食べ物・観葉植物、動物病院の検査結果を撮るだけで、気をつけたいポイントをわかりやすく確認できるアプリです。ペットのアレルギーに合わせたチェックや、家族・シッター向けのお世話カード共有にも対応しています。",
            "zh": "拍一下宠粮配料表、人类食物、室内植物或宠物医院化验单，结合毛孩子的过敏史给出清晰易懂的成分解读与问诊建议，还可一键生成宠物照护卡分享给家人或寄养店。",
        },
        "summary": {
            "en": "{app} requires no account, contains no ads and does not track you across apps or websites. Your pet profiles and scan history stay on your iPhone. Only when you start a scan—and only after you agree on the consent screen—are the photo, text note and basic pet profile context (species, age and allergies) sent through our managed server to Google Gemini AI solely to create your result. Only when you tap Share Care Card are the care card fields you chose to include stored temporarily on our server to display the read-only page.",
            "ja": "{app}はアカウント登録が不要で、広告や他社アプリ・Webサイトをまたぐトラッキングはありません。ペットのプロフィールやスキャン履歴はすべてiPhone内に保存されます。スキャンを実行し、事前の同意画面で同意した場合のみ、送信した写真・入力テキスト・ペットの基本情報（犬・猫の別、年齢、アレルギー）が当社管理のサーバーを経由してGoogle Geminiへ送信されます。また、お世話カードを共有した場合のみ、カードに掲載する項目が閲覧専用ページの表示のため当社サーバーへ一時保存されます。",
            "zh": "{app} 无需注册账号，不含广告，也不进行跨 App 或跨网站追踪。你的宠物档案与历史扫描记录均保存在 iPhone 本机。只有当你主动发起扫描并在知情同意页明确同意后，你提交的照片、补充文字及宠物基本信息（物种、年龄、过敏史）才会经由我们管理的服务器发送至 Google Gemini AI，且仅用于生成本次参考结果。只有当你主动点击「分享照护卡」时，照护卡中的展示字段才会临时保存在我们的服务器上以供只读网页访问。",
        },
        "uses": {
            "en": [
                "<b>Camera and photo library</b>: used only to capture or pick photos of pet food labels, human foods, plants or vet lab reports that you choose to check.",
                "<b>Cloud AI processing (Google Gemini)</b>: submitted photos, text notes and pet context (species, age and allergies) are sent over HTTPS via our managed server (Cloudflare Workers) to Google Gemini solely to produce your result. They are never used for advertising, linked to your identity or used to train third-party AI models. You can revoke AI consent anytime in Settings.",
                "<b>Shareable Care Card</b>: only when you create or update a care card link are the pet care details you entered (such as species, feeding notes, allergies, medications and emergency contact) stored on our server (Cloudflare Workers KV) for up to 90 days so family or a pet sitter can view the read-only page in a browser. Original scan photos are never included.",
                "<b>Anonymous device identifier</b>: a random, non-tracking device ID (not IDFA) is generated locally solely to count your 3 free scans per month.",
            ],
            "ja": [
                "<b>カメラ・写真ライブラリ</b>：原材料表示、食べ物・植物、検査結果の確認のために、ご自身で撮影・選択した画像のみを使用します。",
                "<b>クラウドAI処理（Google Gemini）</b>：送信した写真・入力テキスト・ペットの基本情報（犬・猫の別、年齢、アレルギー）は、結果の作成のみを目的として当社管理のサーバー（Cloudflare Workers）を経由してGoogle GeminiへHTTPSで送信されます。広告目的や第三者のAIモデルの学習には使用せず、個人を特定することもありません。設定画面からいつでもAIデータ送信の同意を取り消せます。",
                "<b>お世話カードの共有リンク</b>：お世話カードのリンクを作成・更新した場合のみ、入力したお世話情報（犬・猫の別、食事メモ、アレルギー、常備薬、緊急連絡先など）を当社サーバー（Cloudflare Workers KV）に最大90日間保存します。保存中は、家族やペットシッターがブラウザから閲覧できます。スキャン時の写真は含まれません。",
                "<b>匿名デバイスID</b>：毎月の無料スキャン回数（月3回）をカウントするためだけに端末内でランダムに生成されるID（IDFAではありません）を使用します。個人特定や追跡には使いません。",
            ],
            "zh": [
                "<b>相机与相册</b>：仅用于拍摄或选取你主动提交的宠粮配料表、人类食物、室内植物或医院化验单照片。",
                "<b>云端 AI 处理（Google Gemini）</b>：你提交的照片、补充文字与宠物基本信息（物种、年龄、过敏史）仅用于生成本次参考结果，会经由我们管理的服务器（Cloudflare Workers）通过 HTTPS 发送至 Google Gemini AI 处理，不用于广告、不关联真实身份，也不用于第三方 AI 模型训练。你随时可在「设置」中撤销同意。",
                "<b>宠物照护卡分享链接</b>：仅当你主动创建或更新照护卡链接时，你填写的照护信息（如物种、喂食说明、过敏史、常用药与紧急联系人）会在我们的服务器（Cloudflare Workers KV）上最多保留 90 天，供家人或寄养店通过浏览器查看只读页面。扫描上传的原始照片不会被包含。",
                "<b>匿名设备标识</b>：仅在 App 内随机生成非追踪用的匿名设备 ID（非 IDFA），用于统计每月 3 次免费扫描额度。",
            ],
        },
        "purchase": {
            "en": "PawClear includes 3 free scans every month and an optional auto-renewing subscription (PawClear Pro: Annual with a 14-day free trial, or Weekly) for unlimited scans. Payments are processed by Apple through the App Store; we never receive your payment details or Apple Account information. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period in iPhone Settings > Apple Account > Subscriptions.",
            "ja": "PawClearは毎月3回まで無料でスキャンでき、回数無制限の自動更新サブスクリプション「PawClear Pro」（14日間の無料トライアル付き年額プラン／週額プラン）も用意しています。無料トライアル期間終了後は、期間終了の24時間前までに解約しない限り自動的に有料プランへ移行し、以降も自動更新されます。決済はApp Storeを通じてAppleが処理し、支払い情報やApple Accountの情報を当社が受け取ることはありません。購入後の管理・解約はiPhoneの「設定」＞Apple Account＞「サブスクリプション」からいつでも行えます。",
            "zh": "PawClear 每月提供 3 次免费扫描，另提供不限次数的自动续期订阅（PawClear Pro：含 14 天免费试用的年度方案或周度方案）。付款由 Apple 通过 App Store 处理，我们不会获取你的付款信息或 Apple 账户信息。除非在当前周期结束前至少 24 小时取消，订阅将自动续期，你随时可在 iPhone「设置」＞ Apple 账户 ＞「订阅」中管理或取消。",
        },
        "delete": {
            "en": "Your pet profiles and scan history are stored locally on your iPhone; deleting the app removes all local data. We do not store user accounts or keep copies of uploaded scan photos after generating your result. Shared care card pages expire automatically after up to 90 days.",
            "ja": "ペットのプロフィールとスキャン履歴はiPhone内に保存され、アプリを削除するとすべて消去されます。当社サーバーにアカウント情報や送信済みの写真を保存することはありません。共有したお世話カードのデータは最大90日で自動的に削除されます。",
            "zh": "你的宠物档案和历史扫描记录均保存在 iPhone 本机，删除 App 即全部清除。我们的服务器不保存用户账号，也不会在生成结果后留存你上传的扫描照片。已分享的宠物照护卡链接数据将在最多 90 天后自动过期删除。",
        },
        "kids": {
            "en": "PawClear is a pet care reference tool for pet owners and does not knowingly collect personal information from children.",
            "ja": "本アプリは飼い主向けのペットケア参考ツールであり、お子さまの個人情報を意図的に収集することはありません。",
            "zh": "本 App 面向宠物主人提供日常照护参考，不会故意收集儿童的个人信息。",
        },
        "safety_h": {"en": "Veterinary disclaimer", "ja": "獣医療に関するご注意", "zh": "兽医免责声明"},
        "safety": {
            "en": "PawClear provides information for reference only and does not replace a licensed veterinarian. If your pet seems unwell or may have eaten something toxic, contact your vet immediately.",
            "ja": "この結果は参考情報であり、獣医師の判断に代わるものではありません。いつもと様子が違う場合や、誤って何かを食べてしまったおそれがある場合は、早めに獣医師にご相談ください。",
            "zh": "PawClear 提供的解读结果仅供参考，不能替代持证兽医的专业判断。如宠物出现异常或疑似误食危险物品，请立即联系兽医就医。",
        },
        "faq": {
            "en": [
                ("I subscribed to PawClear Pro, but my scan limit did not unlock.", "Open Settings in PawClear and tap Restore Purchases while signed in with the same Apple Account you used to subscribe."),
                ("How do I cancel or manage my subscription?", "Open iPhone Settings > Apple Account > Subscriptions and select PawClear."),
                ("How do I revoke AI data sharing consent?", "Open Settings inside PawClear to review or revoke your cloud AI consent at any time. Your saved pet profiles and past scan history remain viewable offline."),
                ("How long does a shared Care Card link stay active?", "Each Care Card link remains viewable in a browser for up to 90 days and can be refreshed anytime from the pet's detail screen."),
                ("Will I lose my pets and scan history if I switch iPhones?", "Your records are stored on your iPhone. Transferring via iCloud or an encrypted computer backup preserves them."),
            ],
            "ja": [
                ("PawClear Proに登録したのに制限が解除されない", "アプリ内の「設定」を開き、「購入を復元」をタップしてください。購入時に使用したApple Accountでサインインしていることをご確認ください。"),
                ("サブスクリプションの解約・変更方法", "iPhoneの「設定」＞Apple Account＞「サブスクリプション」からPawClearを選択して管理・解約できます。"),
                ("AIデータ送信の同意を取り消すには", "アプリ内の「設定」画面からいつでも同意を取り消せます。同意を取り消した後も、保存済みのペット情報や過去のスキャン履歴はオフラインで確認できます。"),
                ("共有したお世話カードはいつまで閲覧できますか？", "作成したリンクは最大90日間ブラウザで閲覧できます。ペット詳細画面からいつでも最新の内容に更新できます。"),
                ("機種変更するとペット情報や履歴は消えますか？", "データはiPhone内に保存されています。iCloudまたはパソコン上の暗号化されたバックアップから新しいiPhoneへ移行すると引き継げます。"),
            ],
            "zh": [
                ("已经订阅了 PawClear Pro，但还是提示次数受限。", "请在 PawClear 的「设置」中点击「恢复购买」，并确认当前登录的是订阅时使用的同一个 Apple 账户。"),
                ("如何取消或管理订阅？", "打开 iPhone「设置」＞ Apple 账户 ＞「订阅」，找到 PawClear 即可管理或取消。"),
                ("如何撤销云端 AI 上传授权？", "随时可在 PawClear 的「设置」页查看并撤销同意。撤销后，已保存的宠物档案和历史扫描记录仍可离线查看。"),
                ("分享出去的宠物照护卡链接有效多久？", "每个照护卡链接最长可在浏览器中查看 90 天，随时可在宠物详情页重新生成最新链接。"),
                ("换手机后宠物档案和历史记录会丢失吗？", "数据保存在 iPhone 本机，通过 iCloud 或电脑加密备份迁移到新 iPhone 即可保留。"),
            ],
        },
    },
    "shelfflip": {
        "name": {"en": "ShelfFlip", "ja": "ShelfFlip", "zh": "ShelfFlip"},
        "updated": {"en": "Last updated: 28 November 2026", "ja": "最終更新日：2026年11月28日", "zh": "最后更新：2026年11月28日"},
        "desc": {
            "en": "Snap a thrift or secondhand find to check recent resale comps, calculate net profit after marketplace fees and shipping, draft ready-to-post listings, and track your inventory and monthly profit.",
            "ja": "商品の写真を1〜2枚撮るだけで、フリマ・オークションの相場と手数料・送料を差し引いた見込み利益をすぐ確認できます。出品文の作成から在庫管理、月ごとの純利益の集計までまとめて行えます。",
            "zh": "拍 1～2 张二手商品照片，几秒查询近期成交行情、自动扣除平台手续费和运费计算预计净利润，一键生成可直接粘贴的上架文案，并管理待卖库存与月度利润账本。",
        },
        "summary": {
            "en": "{app} requires no account, contains no ads and does not track you across apps or websites. Your inventory and profit ledger stay on your iPhone. Only when you run a price lookup—and only after you agree on the consent screen—are the item photos, target marketplace, item note and buy cost sent via our managed server to Google Gemini AI solely to generate your resale estimate and listing draft.",
            "ja": "{app}はアカウント登録が不要で、広告や他社アプリ・Webサイトをまたぐトラッキングはありません。在庫データや利益の記録はすべてiPhone内に保存されます。相場チェックを実行する際、事前の同意画面で同意した場合のみ、送信した商品写真・出品先・商品名メモ・仕入れ値が当社管理のサーバーを経由してGoogle Geminiへ送信されます。",
            "zh": "{app} 无需注册账号，不含广告，也不进行跨 App 或跨网站追踪。你的库存清单与利润账本均保存在 iPhone 本机。只有当你主动发起行情查询并在知情同意页明确同意后，你提交的商品照片、目标平台、商品备注与买入成本才会经由我们管理的服务器发送至 Google Gemini AI，且仅用于生成本次行情参考与上架文案。",
        },
        "uses": {
            "en": [
                "<b>Camera and photo library</b>: used only to capture or pick photos of secondhand items that you choose to appraise.",
                "<b>Cloud AI processing (Google Gemini)</b>: submitted photos, target marketplace, item notes and buy cost are sent over HTTPS via our managed server (Cloudflare Workers) to Google Gemini solely to produce your resale estimate and listing draft. They are never used for advertising, linked to your identity or used to train third-party AI models. You can revoke AI consent anytime in Settings.",
                "<b>Anonymous device identifier</b>: a random, non-tracking device ID (not IDFA) is generated locally solely to count your 3 free lookups per month and enforce fair-use rate limits.",
            ],
            "ja": [
                "<b>カメラ・写真ライブラリ</b>：相場を調べるために、ご自身で撮影・選択した商品の画像のみを使用します。",
                "<b>クラウドAI処理（Google Gemini）</b>：送信した商品写真・出品先・商品名メモ・仕入れ値は、相場チェックと出品文の作成のみを目的として当社管理のサーバー（Cloudflare Workers）を経由してGoogle GeminiへHTTPSで送信されます。広告目的や第三者のAIモデルの学習には使用せず、個人を特定することもありません。設定画面からいつでもAIデータ送信の同意を取り消せます。",
                "<b>匿名デバイスID</b>：毎月の無料枠（月3回）のカウントおよび適正利用の管理のためだけに端末内でランダムに生成されるID（IDFAではありません）を使用します。個人特定や追跡には使用しません。",
            ],
            "zh": [
                "<b>相机与相册</b>：仅用于拍摄或选取你主动提交估价的商品照片。",
                "<b>云端 AI 处理（Google Gemini）</b>：你提交的商品照片、目标平台、商品备注与买入成本仅用于生成本次行情参考与上架文案，会经由我们管理的服务器（Cloudflare Workers）通过 HTTPS 发送至 Google Gemini AI 处理，不用于广告、不关联真实身份，也不用于第三方 AI 模型训练。你随时可在「设置」中撤销同意。",
                "<b>匿名设备标识</b>：仅在 App 内随机生成非追踪用的匿名设备 ID（非 IDFA），用于统计每月 3 次免费查询额度与合理使用防滥用限流。",
            ],
        },
        "purchase": {
            "en": "ShelfFlip includes 3 free cloud lookups every month and an optional auto-renewing subscription (ShelfFlip Pro: Annual with a 7-day free trial, or Weekly) for daily sourcing lookups and listing drafts (fair-use limits apply). Payments are processed by Apple through the App Store; we never receive your payment details or Apple Account information. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period in iPhone Settings > Apple Account > Subscriptions.",
            "ja": "ShelfFlipは毎月3回まで無料で相場チェックができ、日々の仕入れ・出品向けの自動更新サブスクリプション「ShelfFlip Pro」（7日間の無料トライアル付き年額プラン／週額プラン・ご利用回数の上限あり）も用意しています。無料トライアル期間が終了する24時間前までに解約しない限り、期間終了後に自動的に有料プランへ移行し、その後も自動更新されます。決済はApp Storeを通じてAppleが処理し、支払い情報やApple Accountの情報を当社が受け取ることはありません。購入後の管理・解約はiPhoneの「設定」＞Apple Account＞「サブスクリプション」からいつでも行えます。",
            "zh": "ShelfFlip 每月提供 3 次免费查询，另提供面向日常高频淘货的自动续期订阅（ShelfFlip Pro：含 7 天免费试用的年度方案或周度方案，适用合理使用额度）。付款由 Apple 通过 App Store 处理，我们不会获取你的付款信息或 Apple 账户信息。除非在当前周期结束前至少 24 小时取消，订阅将自动续期，你随时可在 iPhone「设置」＞ Apple 账户 ＞「订阅」中管理或取消。",
        },
        "delete": {
            "en": "Your inventory items and profit ledger are stored locally on your iPhone; deleting the app removes all local data. We do not store user accounts or keep copies of uploaded item photos after generating your result.",
            "ja": "在庫データや利益の記録はiPhone内に保存され、アプリを削除するとすべて消去されます。当社サーバーにアカウント情報や送信済みの商品写真を保存することはありません。",
            "zh": "你的库存清单和利润账本均保存在 iPhone 本机，删除 App 即全部清除。我们的服务器不保存用户账号，也不会在生成结果后留存你上传的商品照片。",
        },
        "kids": {
            "en": "ShelfFlip is a resale pricing and inventory tool and does not knowingly collect personal information from children.",
            "ja": "本アプリはリセール向けの相場・在庫管理ツールであり、お子さまの個人情報を意図的に収集することはありません。",
            "zh": "本 App 为二手转卖估价与库存管理工具，不会故意收集儿童的个人信息。",
        },
        "safety_h": {"en": "Marketplace & estimate disclaimer", "ja": "相場・手数料に関するご注意", "zh": "行情与平台免责说明"},
        "safety": {
            "en": "ShelfFlip is an independent tool and is not affiliated with or endorsed by eBay, Poshmark, Depop, Mercari or Yahoo! Auctions. Price ranges, marketplace fees, shipping costs and profit estimates are for reference only.",
            "ja": "本アプリは各マーケットプレイスとは提携していない独立したツールです。表示される相場・販売手数料・送料・見込み利益は参考値であり、実際の売却価格や各サービスの最新条件は出品先にてご確認ください。",
            "zh": "ShelfFlip 为独立工具，与 eBay、Poshmark、Depop、Mercari 或 Yahoo! 拍卖无任何隶属或合作关系。页面展示的成交区间、手续费率、运费与净利润测算仅供参考，请以各平台最新规则及实际成交为准。",
        },
        "faq": {
            "en": [
                ("I subscribed to ShelfFlip Pro, but my lookups did not unlock.", "Open Settings in ShelfFlip and tap Restore Purchases while signed in with the same Apple Account you used to subscribe."),
                ("How do I cancel or manage my subscription?", "Open iPhone Settings > Apple Account > Subscriptions and select ShelfFlip."),
                ("How do I revoke AI data sharing consent?", "Open Settings inside ShelfFlip to review or revoke your cloud AI consent at any time. Your saved inventory and profit ledger remain viewable offline."),
                ("Why is there a fair-use limit on ShelfFlip Pro?", "Each lookup runs live web search grounding and AI image analysis. Fair-use daily and monthly caps are sized generously for everyday thrifting while keeping responses fast and preventing automated abuse."),
                ("Will I lose my inventory and profit records if I switch iPhones?", "Your records are stored on your iPhone. Transferring via iCloud or an encrypted computer backup preserves them."),
            ],
            "ja": [
                ("ShelfFlip Proに登録したのに制限が解除されない", "アプリ内の「設定」を開き、「購入を復元」をタップしてください。購入時に使用したApple Accountでサインインしていることをご確認ください。"),
                ("サブスクリプションの解約・変更方法", "iPhoneの「設定」＞Apple Account＞「サブスクリプション」からShelfFlipを選択して管理・解約できます。"),
                ("AIデータ送信の同意を取り消すには", "アプリ内の「設定」画面からいつでも同意を取り消せます。同意を取り消した後も、保存済みの在庫や利益の記録はオフラインで確認できます。"),
                ("Proプランにも利用回数の上限があるのはなぜですか？", "相場検索と画像解析を安定して高速に提供し、不正な大量アクセスを防ぐため、日々の仕入れに十分な回数の利用上限を設けています。"),
                ("機種変更すると在庫や利益データは消えますか？", "データはiPhone内に保存されています。iCloudまたはパソコン上の暗号化されたバックアップから新しいiPhoneへ移行すると引き継げます。"),
            ],
            "zh": [
                ("已经订阅了 ShelfFlip Pro，但还是提示次数受限。", "请在 ShelfFlip 的「设置」中点击「恢复购买」，并确认当前登录的是订阅时使用的同一个 Apple 账户。"),
                ("如何取消或管理订阅？", "打开 iPhone「设置」＞ Apple 账户 ＞「订阅」，找到 ShelfFlip 即可管理或取消。"),
                ("如何撤销云端 AI 上传授权？", "随时可在 ShelfFlip 的「设置」页查看并撤销同意。撤销后，已保存的库存清单和利润账本仍可离线查看。"),
                ("为什么 ShelfFlip Pro 也有合理使用额度？", "每次查价都会实时联网检索成交行情并解析商品图片。合理使用上限按日常个人淘货高频使用设计，用于保障查询速度稳定并防止异常刷量。"),
                ("换手机后库存和账本数据会丢失吗？", "数据保存在 iPhone 本机，通过 iCloud 或电脑加密备份迁移到新 iPhone 即可完整保留。"),
            ],
        },
    },
    "nightclip": {
        "langs": [("en", "English"), ("ja", "日本語"), ("ko", "한국어"), ("zh", "简体中文")],
        "name": {"en": "Nightclip", "ja": "ぐーすか", "ko": "나이트클립", "zh": "呼噜呼噜"},
        "updated": {"en": "Last updated: 30 November 2026", "ja": "最終更新日：2026年11月30日", "ko": "최종 업데이트: 2026년 11월 30일", "zh": "最后更新：2026年11月30日"},
        "desc": {
            "en": "Start recording, set your iPhone on the nightstand and go to sleep. Nightclip saves only the clips it detects as snoring or sleep talking, so in the morning you can see the summary and timeline and play them back. Your first night is free; recording from the second night on needs Nightclip Premium, a one-time purchase. No subscription.",
            "ja": "録音を始めてiPhoneを枕元に置き、そのまま寝るだけ。いびきや寝言として検出した部分だけを保存し、朝はまとめやタイムラインで結果を確認し、録音を聞けます。最初のひと晩は無料です。2晩目からの録音には、買い切りの「ぐーすか プレミアム」が必要です。サブスクリプションではありません。",
            "ko": "녹음을 시작하고 iPhone을 머리맡에 둔 채 자면 돼요. 코골이나 잠꼬대로 감지된 부분만 저장하고, 아침에 요약과 타임라인으로 확인하며 다시 들을 수 있어요. 첫날 밤은 무료이고, 둘째 날 밤부터 녹음하려면 한 번 구매하는 '나이트클립 프리미엄'이 필요해요. 구독이 아니에요.",
            "zh": "开始录音后把 iPhone 放在枕边睡觉即可。App 只保存检测为打鼾或梦话的片段，早上可以查看小结和时间轴并回放。第一晚免费，从第二晚起录音需要一次性买断的“呼噜呼噜 高级版”，不是订阅。",
        },
        "summary": {
            "en": "{app} does not collect, store on any server or share any personal data. There are no accounts, no app servers, no usage analytics, no ads and no third-party SDKs. Sound is analyzed on your iPhone, and only the detected clips are saved on your iPhone.",
            "ja": "{app}は個人データを収集せず、サーバーに保存したり第三者と共有したりすることもありません。アカウント登録は不要です。アプリ独自のサーバーは設けておらず、利用状況の計測ツール、広告、第三者のSDKも使っていません。音はiPhone上で分析し、検出した部分の録音だけをiPhoneの中に保存します。",
            "ko": "{app}은 개인 데이터를 수집하지 않으며, 서버에 저장하거나 제3자와 공유하지도 않아요. 계정이 필요 없고, 앱 전용 서버도 없으며, 이용 통계 도구·광고·제3자 SDK도 사용하지 않아요. 소리는 iPhone에서 분석하고, 감지된 부분의 녹음만 iPhone 안에 저장해요.",
            "zh": "{app} 不收集个人数据，也不会把数据存到服务器或分享给第三方。不需要账号，没有 App 自己的服务器，也不使用使用情况统计、广告或任何第三方 SDK。声音只在 iPhone 上分析，只有检测到的片段会保存在 iPhone 里。",
        },
        "uses": {
            "en": [
                "<b>Microphone</b>: while you record, sound is analyzed on your iPhone with Apple's built-in sound classification to find snoring and sleep talking. Only the detected parts are saved, up to 30 seconds each, with a few seconds before and after. The whole night is never kept, and the app never sends recordings or results to us or anyone else.",
                "<b>Sharing</b>: the app never sends recordings on its own. You can share a clip yourself, for example in Messages.",
                "<b>Live Activity and widgets</b>: the Live Activity shows the elapsed recording time and the time detected as snoring on your Lock Screen; the widget shows a summary of your results on your Home Screen. This data is passed between the app and its widget on your iPhone only.",
                "<b>Recording while locked</b>: recording continues when you lock your iPhone. Music playing in other apps may be picked up in recordings.",
            ],
            "ja": [
                "<b>マイク</b>：録音中の音は、iPhoneに備わっている音の分類機能を使ってiPhone上で分析し、いびきや寝言を見つけます。保存するのは検出した部分だけ（前後の数秒を含め、1件あたり最長30秒）で、ひと晩ぶんの録音をまるごと残すことはありません。アプリが録音や分析結果を私たちや第三者に送信することはありません。",
                "<b>録音を送る</b>：アプリが録音を自動で送信することはありません。ご自身で送る操作をしたときだけ、メッセージなどで録音を共有できます。",
                "<b>ライブアクティビティとウィジェット</b>：ライブアクティビティでは、ロック画面に録音の経過時間や、いびきとして検出した時間を表示します。ウィジェットでは、ホーム画面に録音結果の概要を表示します。表示用のデータは、iPhoneの中でアプリとウィジェットの間で受け渡すだけです。",
                "<b>ロック中の録音</b>：iPhoneをロックしても録音は続きます。ほかのアプリで流している音楽が、録音に入ることがあります。",
            ],
            "ko": [
                "<b>마이크</b>: 녹음하는 동안 소리는 Apple이 제공하는 iPhone 내장 소리 분류 기능으로 iPhone에서 분석해 코골이와 잠꼬대를 찾아요. 감지된 부분만 앞뒤 몇 초를 포함해 1건당 최대 30초씩 저장하며, 밤새 녹음을 통째로 남기지 않아요. 앱이 녹음이나 분석 결과를 저희나 제3자에게 전송하는 일은 없어요.",
                "<b>녹음 보내기</b>: 앱이 녹음을 자동으로 보내는 일은 없어요. 직접 보내기를 선택하면 메시지 등으로 녹음을 공유할 수 있어요.",
                "<b>실시간 현황과 위젯</b>: 실시간 현황은 잠금 화면에 녹음 경과 시간과 코골이로 감지된 시간을, 위젯은 홈 화면에 결과 요약을 보여 줘요. 이 데이터는 iPhone 안에서 앱과 위젯 사이에서만 주고받아요.",
                "<b>잠금 중 녹음</b>: iPhone을 잠가도 녹음은 계속돼요. 다른 앱에서 튼 음악이 녹음에 들어갈 수 있어요.",
            ],
            "zh": [
                "<b>麦克风</b>：录音时，声音在 iPhone 上用 Apple 内置的声音分类功能分析，找出打鼾和梦话。只保存检测到的部分（含前后几秒，每段最长 30 秒），不会保留整晚的录音，App 也不会把录音或分析结果发送给我们或任何第三方。",
                "<b>发送录音</b>：App 不会自动发送录音。只有在你自己选择发送时，才会通过“信息”等方式分享录音。",
                "<b>实时活动和小组件</b>：实时活动在锁定屏幕上显示已录时长和检测到的打鼾时长，小组件在主屏幕上显示结果摘要。这些数据只在 iPhone 内部于 App 和小组件之间传递。",
                "<b>锁屏时录音</b>：锁定 iPhone 后录音会继续。其他 App 正在播放的音乐可能会被录进去。",
            ],
        },
        "purchase": {
            "en": "Your first night of recording is free. Nightclip Premium is a one-time purchase, not a subscription, processed by Apple through the App Store. We never receive your payment details or Apple Account information.",
            "ja": "最初のひと晩の録音は無料です。「ぐーすか プレミアム」は買い切りで、サブスクリプションではありません。お支払いはApp Storeで行われ、Appleが決済を取り扱います。アプリの提供元が、お支払い情報やApple Accountのアカウント情報を受け取ることはありません。",
            "ko": "첫날 밤 녹음은 무료예요. '나이트클립 프리미엄'은 한 번 구매로, 구독이 아니에요. 결제는 App Store를 통해 Apple이 처리하며, 저희는 결제 정보나 Apple 계정 정보를 받지 않아요.",
            "zh": "第一晚的录音免费。“呼噜呼噜 高级版”为一次性买断，不是订阅，由 Apple 通过 App Store 处理付款。我们不会收到你的付款信息或 Apple 账户信息。",
        },
        "delete": {
            "en": "Recordings and nightly records are stored only on your iPhone. You can delete recordings one at a time or a whole night at once; to delete all nights and recordings, use the app's Settings. Deleting the app removes its data from your iPhone. Like other app data, they may be included in your own iCloud or computer backups of your iPhone.",
            "ja": "録音と夜ごとの記録はiPhoneの中だけに保存されます。録音は1件ずつ、またはひと晩の記録ごとに削除できます。すべての記録と録音を削除するには、アプリの「設定」を開いてください。アプリを削除すると、iPhone上のアプリ内データが削除されます。ほかのアプリのデータと同じく、ご自身のiPhoneのバックアップ（iCloudやパソコン）に含まれる場合があります。",
            "ko": "녹음과 밤마다의 기록은 iPhone 안에만 저장돼요. 녹음은 1건씩 또는 하룻밤 기록 단위로 삭제할 수 있고, 모든 기록과 녹음은 앱의 설정에서 삭제할 수 있어요. 앱을 삭제하면 iPhone에 있는 앱 데이터가 지워져요. 다른 앱 데이터와 마찬가지로 iPhone의 백업(iCloud나 컴퓨터)에 포함될 수 있어요.",
            "zh": "录音和每晚的记录只保存在你的 iPhone 上。可以逐段删除录音或删除整晚记录；要删除所有记录和录音，请打开 App 的“设置”。删除 App 会清除 iPhone 上的 App 数据。和其他 App 的数据一样，它们可能包含在你自己的 iPhone 备份（iCloud 或电脑）中。",
        },
        "kids": {
            "en": "Because the app collects no personal data, it collects none from children either.",
            "ja": "本アプリは個人データを収集しないため、お子さまの個人データも収集しません。",
            "ko": "이 앱은 개인 데이터를 수집하지 않으므로 어린이의 개인 데이터도 수집하지 않아요.",
            "zh": "本 App 不收集任何个人数据，因此也不会收集儿童的个人数据。",
        },
        "safety_h": {"en": "Please note", "ja": "ご注意", "ko": "참고해 주세요", "zh": "注意事项"},
        "safety": {
            "en": "Nightclip is not a medical device. Use it as a personal log. If you have concerns about your sleep or health, talk to a doctor. The time shown as snoring is an estimate based on sound classification. If someone else's snoring or voice may be recorded, get their consent before you start.",
            "ja": "本アプリは医療機器ではありません。日々の記録としてお使いください。睡眠や体調について気になることがあれば、医師にご相談ください。「いびき（検出）」の時間は、音の分類による推定です。ほかの人のいびきや声が入る場合は、録音を始める前に本人の同意を得てください。",
            "ko": "이 앱은 의료기기가 아니에요. 일상 기록용으로 사용해 주세요. 수면이나 건강이 걱정된다면 의사와 상담해 주세요. '코골이(감지)' 시간은 소리 분류에 따른 추정치예요. 다른 사람의 코골이나 목소리가 녹음될 수 있다면, 녹음을 시작하기 전에 동의를 받아 주세요.",
            "zh": "本 App 不是医疗器械，请作为日常记录使用。如果对睡眠或身体状况有疑虑，请咨询医生。“打鼾（检测）”的时长是根据声音分类得出的估算。如果可能录到别人的鼾声或说话声，请在开始录音前征得对方同意。",
        },
        "faq": {
            "en": [
                ("I bought Nightclip Premium, but recordings are still locked.", "Open Settings in the app and tap Restore Purchases, using the same Apple Account you bought with."),
                ("Does recording continue when the screen is locked?", "Yes. Start recording and lock your iPhone. Please don't force-quit the app from the app switcher, because that stops the recording. If a call or alarm interrupts it, the app tries to resume recording automatically afterward."),
                ("The TV or my partner's voice was saved as sleep talking.", "Sound classification can't tell whose voice it is. Swipe the recording to delete it or move it to “Not Me”; the summary updates."),
                ("How much battery does it use?", "It depends on your iPhone model and how long you record. If you charge while recording, keep your iPhone on a nightstand, not under a pillow or blanket."),
                ("Will I lose my recordings if I change iPhone?", "Recordings are stored on your iPhone. If you set up a new iPhone from a backup (iCloud or computer) that includes them, they carry over."),
            ],
            "ja": [
                ("プレミアムを購入したのに、録音がロックされたままです。", "購入時と同じApple Accountをお使いか確認し、アプリの「設定」で「購入を復元」をタップしてください。"),
                ("画面をロックしても録音は続きますか？", "はい。録音を始めてからiPhoneをロックしてください。アプリの切り替え画面から上にスワイプしてアプリを終了すると、録音も止まります。通話やアラームで中断した場合は、中断後に自動で録音の再開を試みます。"),
                ("テレビや家族の声が寝言として保存されました。", "音の分類では、だれの声かまでは区別できません。録音を左にスワイプして削除するか、「自分の音ではない」に移してください。まとめの数字も更新されます。"),
                ("バッテリーはどのくらい減りますか？", "バッテリーの減り方は、機種や録音時間によって異なります。充電しながら使う場合は、iPhoneを枕元の台など、布団や枕で覆われない場所に置いてください。"),
                ("機種変更すると録音は消えますか？", "録音はiPhoneの中に保存されています。録音を含むバックアップ（iCloudまたはパソコン）から新しいiPhoneを復元すると、録音を引き継げます。"),
            ],
            "ko": [
                ("프리미엄을 구입했는데 녹음이 아직 잠겨 있어요.", "앱의 설정에서 '구입 항목 복원'을 탭해 주세요. 구입할 때와 같은 Apple 계정을 사용해 주세요."),
                ("화면을 잠가도 녹음이 계속되나요?", "네. 녹음을 시작한 뒤 iPhone을 잠그면 돼요. 앱 전환 화면에서 앱을 위로 밀어 종료하면 녹음도 멈춰요. 전화나 알람으로 중단되면, 끝난 뒤 자동으로 녹음 재개를 시도해요."),
                ("TV나 가족의 목소리가 잠꼬대로 저장됐어요.", "소리 분류로는 누구의 목소리인지까지 구별할 수 없어요. 녹음을 왼쪽으로 밀어 삭제하거나 '내 소리 아님'으로 옮겨 주세요. 요약 숫자도 함께 바뀌어요."),
                ("배터리는 얼마나 줄어드나요?", "기기와 녹음 시간에 따라 달라요. 충전하면서 사용할 때는 iPhone을 협탁처럼 이불이나 베개에 덮이지 않는 곳에 두세요."),
                ("기기를 바꾸면 녹음이 사라지나요?", "녹음은 iPhone 안에 저장돼 있어요. 녹음이 포함된 백업(iCloud나 컴퓨터)으로 새 iPhone을 복원하면 이어서 쓸 수 있어요."),
            ],
            "zh": [
                ("已经购买了高级版，但录音仍然是锁定的。", "在 App 的“设置”里点“恢复购买”，并确保使用的是购买时的同一个 Apple 账户。"),
                ("锁屏后还会继续录音吗？", "会。开始录音后锁定 iPhone 即可。请不要在 App 切换器里上滑关闭 App，那样录音也会停止。如果被电话或闹钟打断，结束后会自动尝试继续录音。"),
                ("电视或家人的声音被当作梦话保存了。", "声音分类无法区分是谁的声音。把这段录音向左滑动删除，或移到“不是我”，小结的数字也会随之更新。"),
                ("耗电多吗？", "耗电量因机型和录音时长而异。如果边充电边使用，请把 iPhone 放在床头柜等不会被被子或枕头盖住的地方。"),
                ("换手机后录音会丢吗？", "录音保存在 iPhone 本机。用包含录音的备份（iCloud 或电脑）恢复新 iPhone，即可保留录音。"),
            ],
        },
    },
    "macdeck": {
        "langs": [("en", "English"), ("ja", "日本語"), ("zh", "简体中文")],
        "name": {"en": "RemoAir", "ja": "RemoAir", "zh": "掌幕"},
        "updated": {"en": "Last updated: 26 December 2026", "ja": "最終更新日：2026年12月26日", "zh": "最后更新：2026年12月26日"},
        "download_box": {
            "en": (
                "Download Free Desktop Companion App",
                "Install on your Mac or Windows computer to pair with your iPhone or iPad. Free forever with no account required.",
                "Download for macOS (Apple Silicon)",
                "https://apps.xfapps.uk/remoair/updates/RemoAir-mac-arm64.dmg",
                "Download for Windows (64-bit)",
                "https://apps.xfapps.uk/remoair/updates/RemoAir-win-x64-Setup.exe",
                "macOS builds are signed with Developer ID and notarized by Apple. Windows tip: If SmartScreen appears, click More info &gt; Run anyway.",
            ),
            "ja": (
                "無料のパソコン版をダウンロード",
                "iPhone・iPadと接続するMacまたはWindowsパソコンにインストールして使います。アカウント登録不要でずっと無料です。",
                "macOS版をダウンロード（Apple Silicon）",
                "https://apps.xfapps.uk/remoair/updates/RemoAir-mac-arm64.dmg",
                "Windows版をダウンロード（64-bit）",
                "https://apps.xfapps.uk/remoair/updates/RemoAir-win-x64-Setup.exe",
                "※macOS版はAppleのDeveloper IDで署名・公証済みのため、そのまま開けます。WindowsでSmartScreenが表示された場合は「詳細情報」＞「実行」を選んでください。",
            ),
            "zh": (
                "下载免费电脑伴侣端",
                "安装到你需要被控的 Mac 或 Windows 电脑上，免注册永久免费，扫码即可与手机配对。",
                "下载 macOS 版（Apple 芯片）",
                "https://apps.xfapps.uk/remoair/updates/RemoAir-mac-arm64.dmg",
                "下载 Windows 版（64 位）",
                "https://apps.xfapps.uk/remoair/updates/RemoAir-win-x64-Setup.exe",
                "macOS 版已通过 Apple 官方签名与公证，双击即可直接打开。Windows 如出现 SmartScreen 提示，点击“更多信息”＞“仍要运行”。",
            ),
        },
        "site_banner": {
            "en": ("RemoAir has moved to a new official website for faster downloads and full product details.", "Visit remoair.xfapps.uk", "https://remoair.xfapps.uk/"),
            "ja": ("RemoAirの公式サイトは新しい短いURLへ移転しました。パソコン版のダウンロードや詳しい機能紹介はこちらをご覧ください。", "remoair.xfapps.uk を開く", "https://remoair.xfapps.uk/"),
            "zh": ("掌幕 RemoAir 正式官网已迁至更短的新域名，电脑版下载与完整功能介绍请前往新官网。", "打开 remoair.xfapps.uk", "https://remoair.xfapps.uk/"),
        },
        "privacy_banner": {
            "en": 'This policy is also available on our new official site: <a href="https://remoair.xfapps.uk/privacy/">remoair.xfapps.uk/privacy/</a>.',
            "ja": '最新版のプライバシーポリシーは新しい公式サイトでも公開しています：<a href="https://remoair.xfapps.uk/privacy/">remoair.xfapps.uk/privacy/</a>',
            "zh": '本隐私政策已同步迁至新官网：<a href="https://remoair.xfapps.uk/privacy/">remoair.xfapps.uk/privacy/</a>',
        },
        "desc": {
            "en": "Control your Mac or Windows PC directly from iPhone or iPad with low-latency streaming, portrait virtual display, two-way voice, and fast file transfer. No account, no ads, and no tracking. Connect seamlessly on local Wi-Fi or from anywhere via end-to-end encrypted peer-to-peer signaling. Free for 1 computer on local Wi-Fi; upgrade to RemoAir Pro via Lifetime one-time purchase or Annual subscription (7-day free trial; auto-renews unless cancelled anytime in iPhone Settings > Apple Account > Subscriptions).",
            "ja": "iPhone・iPadから自分のMacやWindowsパソコンへ直接接続し、低遅延の画面共有・縦画面仮想ディスプレイ・双方向音声・ファイル転送ができるリモートデスクトップツールです。アカウント登録・広告・トラッキングは一切不要。外出先でも、安全な仕組みでパソコンにすぐ接続できます。同一Wi-Fi内の1台への接続は継続して無料で使えます。外出先からの接続や縦画面仮想ディスプレイ、音声機能は買い切りまたは年額プラン（7日間無料トライアル付き・自動更新、iPhoneの「設定」＞Apple Account＞サブスクリプションからいつでも解約できます）のRemoAir Proで利用できるようになります。",
            "zh": "无需注册账号、无广告、无追踪，用 iPhone / iPad 点对点加密直连你的 Mac 或 Windows 电脑。支持低延迟高清画面、手机竖屏虚拟屏、双向语音对话与高速文件互传。同一局域网连接 1 台电脑永久免费；外出随时远控、多台电脑同步、竖屏虚拟屏与语音功能可通过「掌幕 Pro」一次买断或含 7 天免费试用的年度订阅解锁（试用期满自动续期，可随时在 iPhone「设置」＞Apple Account＞「订阅」中取消）。",
        },
        "summary": {
            "en": "{app} connects your iPhone or iPad directly to your computer over your local network, end-to-end encrypted peer-to-peer (WebRTC), or your own private tunnel. We require no accounts, show no ads, perform no tracking, and never record or store your screen, audio, or files. When connecting outside your local Wi-Fi, a lightweight zero-knowledge signaling service (signal.xfapps.uk) relays only end-to-end encrypted (AES-256-GCM) handshake messages so your devices can find each other. Plaintext pairing keys are never sent to the server (authentication uses only a one-way SHA-256 hash) and are stored encrypted in your Apple Keychain.",
            "ja": "{app}は、iPhone・iPadとお使いのパソコンをローカルネットワーク、暗号化P2P直接接続（WebRTC）、またはご自身で設定したプライベートトンネル（中継用のサーバー）経由で結びます。アカウント登録・広告・トラッキングは一切なく、画面の映像・音声・ファイルをサーバーに記録・保存しません。外出先でP2P直接接続を始めるときのみ、シンプルな暗号化シグナリングサービス（signal.xfapps.uk：接続開始の仲介のみ）が、エンドツーエンド暗号化（AES-256-GCM）された接続開始に必要な情報だけを中継します。ペアリング用の平文（暗号化されていない状態）のキーはサーバーへ送られず（照合にはSHA-256による一方向性ハッシュのみを使用）、端末内ではAppleのキーチェーンに暗号化して保存されます。",
            "zh": "{app} 通过本地局域网、端到端加密点对点直连（WebRTC）或你自建的加密隧道，将 iPhone / iPad 与你自己的电脑直接相连。我们无需注册账号、无广告、无行为追踪，也绝不录制、查看或存储你的屏幕画面、音频和文件。仅在外出发起跨网直连时，通过轻量级零知识加密牵线服务（signal.xfapps.uk）中转端到端加密（AES-256-GCM）的握手暗号，帮助手机与电脑直接找到彼此；明文配对密钥永不上传服务器（身份校验仅使用单向 SHA-256 摘要），并加密保存在系统 Apple 钥匙串中。",
        },
        "uses": {
            "en": [
                "<b>Local Network</b>: discovers your Mac or Windows companion host on the same Wi-Fi network and establishes direct sessions.",
                "<b>Encrypted Signaling (signal.xfapps.uk)</b>: used only when connecting outside local Wi-Fi to relay end-to-end encrypted handshake messages (AES-256-GCM). It never receives, inspects, or stores your screen video, audio, files, clipboard, or plaintext pairing keys.",
                "<b>Optional Encrypted Relay (future / currently disabled)</b>: on very restrictive corporate or cellular networks where direct peer-to-peer cannot pass, an optional encrypted relay fallback may be offered in the future. Traffic would pass through encrypted without recording, storage, or inspection.",
                "<b>Camera</b>: scans the pairing QR code displayed on your computer so you do not have to type keys manually. No photos or video are saved or uploaded.",
                "<b>Microphone</b>: streams your voice directly to your computer only when you turn on the microphone or use push-to-talk. Never recorded or sent to any third party.",
                "<b>Photos and Files</b>: lets you pick photos or documents to transfer directly to your own computer when you tap upload.",
                "<b>iCloud Sync (Optional)</b>: if enabled in Settings, syncs your host list, shortcut profiles, and preferences across your iPhone and iPad via your private Apple iCloud account. Pairing tokens sync only via Apple Keychain.",
            ],
            "ja": [
                "<b>ローカルネットワーク</b>：同じWi-Fi内にあるお使いのMacやWindowsパソコンを見つけ、直接接続するために使います。",
                "<b>暗号化シグナリング（signal.xfapps.uk）</b>：外出先でP2P直接接続を始める際、エンドツーエンド暗号化された接続開始情報だけを中継します。画面の映像・音声・ファイル・クリップボード・平文のペアリングキーを受け取ったり保存したりすることはありません。",
                "<b>将来の暗号化リレーについて（任意・現在無効）</b>：一部の制限が厳しい社内ネットワークなどでP2P直接接続が通らない場合に備え、将来的に暗号化リレーを任意オプションとして提供する可能性があります。その場合も通信は暗号化されたまま通過するのみで、録画・保存・閲覧は一切しません。",
                "<b>カメラ</b>：パソコン画面のペアリング用QRコードを読み取るためだけに使います。画像や映像の保存・外部送信はしません。",
                "<b>マイク</b>：マイクをオンにしたとき、またはプッシュトーク（押している間だけ話せる機能）を使ったときだけ、パソコンへ音声を直接送ります。録音や第三者への送信はしません。",
                "<b>写真・ファイル</b>：選択した写真や書類をパソコンへ直接転送するときだけアクセスします。",
                "<b>iCloud同期（任意）</b>：設定でオンにした場合、接続先一覧（ホスト一覧）やショートカット設定をお使いのApple iCloud経由でiPhoneとiPadの間で同期します。ペアリング用トークンはAppleのキーチェーンのみに暗号化保存されます。",
            ],
            "zh": [
                "<b>本地网络</b>：用于发现同一 Wi-Fi 下的自有 Mac / Windows 电脑并建立直连。",
                "<b>云端加密牵线信令（signal.xfapps.uk）</b>：仅在外出发起跨网点对点直连时，中转端到端加密（AES-256-GCM）的握手暗号。它不接收、不查看也不存储屏幕画面、音频、文件、剪贴板或明文配对密钥。",
                "<b>未来可选的加密中转兜底（当前已关闭）</b>：若遇到限制严格的公司或移动网络导致无法点对点直连，未来可能提供可选的加密中转兜底通道；即便启用，数据也仅以加密形式瞬时转发，绝不录屏、不存储、不查看。",
                "<b>相机</b>：仅用于扫描电脑端显示的配对二维码，不会保存或上传任何画面。",
                "<b>麦克风</b>：仅在你主动开启麦克风或按住说话时，将语音直接发往你自己的电脑，绝不录音或发给第三方。",
                "<b>相册与文件</b>：仅在你主动选择照片或文件上传时，将其直接发送至你自己的电脑。",
                "<b>iCloud 同步（可选）</b>：开启后通过你自己的 Apple iCloud 在 iPhone 与 iPad 间同步主机列表、快捷键方案与偏好；配对密钥仅经 Apple 钥匙串加密同步。",
            ],
        },
        "delete": {
            "en": "Your data is stored only on your iPhone/iPad (and in your private Apple iCloud account if you enable optional iCloud Sync). Deleting the app removes all local data. Our signaling server never stores screen video, audio, files, or session recordings.",
            "ja": "データはiPhoneやiPadの中（および任意のiCloud同期を有効にした場合はお使いのiCloud内）だけに保存されます。アプリを削除すると端末内のデータはすべて削除されます。シグナリングサーバーは画面の映像・音声・ファイル・接続履歴を保存しません。",
            "zh": "你的数据仅保存在你的 iPhone / iPad 本机（若主动开启可选 iCloud 同步，则同步保存在你私有的 Apple iCloud 账户中）。删除 App 即清除全部本地数据；加密牵线信令服务器不保存任何屏幕画面、音频、文件或操作记录。",
        },
        "purchase": {
            "en": "Purchases and subscriptions are handled by Apple through the App Store. We never see your payment details. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period in iPhone Settings > Apple Account > Subscriptions.",
            "ja": "購入およびサブスクリプションの決済はすべてAppleのApp Storeが処理します。クレジットカード等の決済情報が開発者に共有されることはありません。サブスクリプションは期間終了の24時間前までに解約しない限り自動更新されます。解約はiPhoneの「設定」＞Apple Account＞サブスクリプションからいつでも手続きできます。",
            "zh": "内购与订阅均由苹果 App Store 处理，我们无法看到你的支付信息。年度订阅在周期结束前 24 小时未取消将自动续期，随时可在 iPhone「设置」＞Apple Account＞「订阅」中取消。",
        },
        "faq": {
            "en": [
                ("How do I set up my Mac or Windows PC?", "Install the free RemoAir companion app on your Mac or Windows computer, grant Screen Recording and Accessibility permissions when prompted, click Show Pairing QR Code, and scan it in the iPhone app to connect in seconds."),
                ("When connecting remotely, do my screen or files pass through your server?", "No. Your iPhone or iPad connects directly to your computer via encrypted peer-to-peer data channels (DTLS/SCTP). We use a lightweight zero-knowledge signaling service (signal.xfapps.uk) strictly to exchange end-to-end encrypted handshake messages at connection start—we cannot view your screen, audio, files, or plaintext pairing keys. An optional encrypted relay fallback for highly restrictive networks is currently disabled; even if offered in the future, traffic would never be recorded or stored."),
                ("What is free, and what requires RemoAir Pro?", "Connecting 1 computer on the same local Wi-Fi (touch, trackpad, keyboard, clipboard, and small files) is free forever with no ads or account. RemoAir Pro unlocks remote anywhere access, unlimited hosts & iCloud sync, portrait Retina virtual display, two-way voice & Lock Screen controls, AI app shortcut packs, privacy screen, and large file transfer. Available as a one-time Lifetime buyout or Annual plan with a 7-day free trial."),
                ("Why did the app use battery in the background?", "Background lock-screen voice keeps audio streaming while your screen is off. It is off by default to save battery—when off, locking your iPhone pauses video and audio immediately. Turn on “Keep Voice Active When Locked” in Settings or Controls only when you want hands-free voice chat while locked."),
                ("How do I restore my purchase or cancel a subscription?", "Open Settings in the app and tap Restore Purchases using the same Apple Account. To manage or cancel an Annual subscription, open iPhone Settings > Apple Account > Subscriptions."),
                ("Which open-source libraries does RemoAir use?", "Encrypted peer-to-peer DataChannel transport uses unmodified libdatachannel (MPL-2.0) and OpenSSL (Apache License 2.0). Full license texts and source links are available in Settings > Open Source Licenses inside the app."),
            ],
            "ja": [
                ("パソコン側の準備はどうすればいいですか？", "無料のRemoAirパソコン版をMacまたはWindowsにインストールし、案内に沿って画面収録・アクセシビリティ権限を許可してください。画面のQRコードを表示してiPhoneで読み取るだけで数秒で接続できます。"),
                ("外出先から接続するとき、画面やデータはサーバーを通りますか？", "いいえ。通常はiPhone・iPadとお使いのパソコンがP2Pの暗号化通信（DTLS/SCTP）で直接やり取りします。接続のきっかけ作りにだけ暗号化シグナリング（signal.xfapps.uk）を使いますが、やり取りする接続情報はエンドツーエンド暗号化されているため、運営側からも画面の映像・音声・ファイル・平文（暗号化されていない状態）のキーを見ることはできません。将来、P2Pが通りにくい環境向けに任意の暗号化リレーを提供する場合も、録音・録画・保存は一切しません（現在は無効です）。"),
                ("無料版とRemoAir Pro（有料版）の違いは？", "同一Wi-Fi内での1台への接続（タッチ操作・キーボード・クリップボード・小容量ファイル転送）は登録不要・広告なしで継続して無料で使えます。RemoAir Proでは外出先からの接続、複数台管理・iCloud同期、縦画面仮想ディスプレイ、双方向音声・ロック画面操作、AIアプリ別ショートカット、プライバシー画面、大容量ファイル転送が使えます。買い切りプランまたは7日間無料トライアル付きの年額プランを選べます（表示価格はすべて税込です）。"),
                ("バックグラウンドでのバッテリー消費を抑えるには？", "「ロック中も音声通話を継続」をオフにしておくと、画面ロックや別アプリへの切り替え時に映像と音声を自動で停止し、バッテリー消費を抑えます（初期設定は省電力のオフです）。ロックしたまま音声会話したいときだけ設定またはコントロール画面からオンにしてください。"),
                ("購入の復元やサブスクリプションの解約方法は？", "機種変更時などは、購入時と同じApple Accountでサインインした状態でアプリの「設定」＞「購入を復元」をタップしてください。年額プランの解約はiPhoneの「設定」＞Apple Account＞サブスクリプションからいつでも手続きできます。"),
                ("オープンソースライブラリは何を使っていますか？", "暗号化P2Pデータチャネル通信には、libdatachannel（MPL-2.0）とOpenSSL（Apache License 2.0）を未改変のまま利用しています。ライセンス全文とソースコードの入手方法は、アプリ内の「設定」＞「オープンソースライセンス」で確認できます。"),
            ],
            "zh": [
                ("电脑端怎么安装和配对？", "在你的 Mac 或 Windows 电脑上安装免费的「掌幕 / RemoAir」电脑伴侣端，按提示打开录屏与辅助功能权限，点击“显示配对二维码”，用手机 App 扫一扫即可秒连，全程无需注册账号。"),
                ("外出跨网远控时，屏幕画面和文件会经过你们的服务器吗？", "不会。默认情况下，手机与你的电脑通过端到端加密的点对点直连通道（DTLS/SCTP）直接传输数据。仅在建立连接瞬间使用零知识加密牵线服务（signal.xfapps.uk）转发端到端加密的握手暗号，运营方无法看到屏幕画面、声音、文件或明文配对密钥。针对极少数严控网络，未来可能提供可选的加密中转兜底（当前已关闭），即便开启也绝不录屏或保存任何数据。"),
                ("免费版和专业版（Pro）有什么区别？", "同一 Wi-Fi 局域网内连接 1 台电脑（触控、鼠键、剪贴板和小文件传输）永久免费、无广告。升级「掌幕 Pro」（提供一次买断永久使用，或含 7 天免费试用的年度订阅）可解锁随时外网远控、不限电脑台数与 iCloud 同步、手机竖屏高清虚拟屏、双向语音与锁屏语音控制、AI 应用专属快捷栏、防窥黑屏及大文件高速互传。"),
                ("如何避免锁屏后后台耗电？", "默认关闭「锁屏与后台保持语音通话」以最大程度省电——锁屏或切到其他 App 时会自动暂停画面与音频连接。只有需要锁屏语音聊 AI 或远程通话时，再到设置或控制中心一键开启即可。"),
                ("如何恢复购买或取消订阅？", "换机或重装后，使用原 Apple 账户在 App「设置」中点击「恢复购买」即可恢复权益。年度订阅可随时在 iPhone「设置」＞Apple Account＞「订阅」中取消。"),
                ("掌幕使用了哪些开源组件？", "点对点加密数据通道基于未改动的 libdatachannel（MPL-2.0）和 OpenSSL（Apache License 2.0）构建。完整许可文本与源代码地址可在 App「设置」＞「开源许可」中查看。"),
            ],
        },
    },
    "pairpane": {
        "langs": [("en", "English"), ("ja", "日本語"), ("zh", "简体中文")],
        "name": {"en": "PairPane", "ja": "ペアペイン", "zh": "双人窗格"},
        "updated": {"en": "Last updated: 26 December 2026", "ja": "最終更新日：2026年12月26日", "zh": "最后更新：2026年12月26日"},
        "desc": {
            "en": "An ad-free shared blackboard and paper journal for couples, spouses, and families. Share handwritten notes, live statuses, plans, and countdowns across iPhone and an install-free browser companion. One membership covers both partners.",
            "ja": "恋人・夫婦・家族のための広告ゼロの共有ボードです。手書きメモ、いまのひとこと、予定、カウントダウンをiPhoneとインストール不要のブラウザ版で共有できます。1人の加入でふたりとも使えます。",
            "zh": "专为情侣、夫妻与家人打造的零广告共享生活面板。在温暖和纸与哑光黑板间分享手写便签、实时状态、共享日程与倒数日，并提供免装网页版照顾安卓家人。一人付费，两人共用。",
        },
        "summary": {
            "en": "{app} requires no email or phone signup, shows no ads, and performs no cross-app tracking. Notes and countdowns are saved locally first so drafts are never lost offline. When you pair a room, only your room data (simplified handwritten strokes, short captions, live status, and shared events) syncs through our isolated server (pane.xfapps.uk) so both partners and the optional browser link can view updates. You can unpair and delete room data anytime in Settings.",
            "ja": "{app}はメールアドレスや電話番号の登録が不要で、広告やトラッキングは一切ありません。手書きメモや予定はまず端末内に安全に保存され、オフラインでも消えません。ルームを作成・参加したときのみ、手書きの線データ・ひとこと・いまの様子・共有予定を専用サーバー（pane.xfapps.uk）で同期し、ペアの相手とブラウザ版で確認できます。設定の「ペアを解除」からいつでもクラウド上のルームデータを削除できます。",
            "zh": "{app} 无需邮箱或手机号注册，永久零广告，不进行跨应用追踪。手写便签与日程优先保存在本机，断网也不丢草稿。仅在你主动创建或加入双人房间后，精简的手写笔迹、附言、实时状态与共享日程会经由独立隔离的同步服务（pane.xfapps.uk）在两人及免装网页版之间同步。你可随时在「配对 → 解除配对」一键删除云端房间数据。",
        },
        "uses": {
            "en": [
                "<b>Shared Room Sync (pane.xfapps.uk)</b>: stores your room's handwritten strokes, short captions, live status, shared plans, and shared membership status so both partners stay in sync. Logs contain only status codes and timestamps—never your note text or names.",
                "<b>Install-Free Browser Link</b>: accessible only via your room's private high-entropy link so an Android partner can view and reply without installing an app.",
                "<b>On-Device Safety Storage</b>: uses atomic writes with a local backup copy to prevent corruption across app and widget processes.",
                "<b>Diagnostics Log (Optional)</b>: records timestamps, refresh quota counts, and error codes locally on your device only. Notes and names are never included.",
            ],
            "ja": [
                "<b>共有ルーム同期（pane.xfapps.uk）</b>：手書きの線データ、短いメモ、いまの様子、共有予定、ふたり共有のメンバーシップ状態だけを同期します。サーバーログに本文や名前は一切記録しません。",
                "<b>ブラウザ版リンク（インストール不要）</b>：ルーム専用の推測されにくいリンクを知っている相手だけが、Androidなどのブラウザから閲覧・返信できます。",
                "<b>端末内の安全保存</b>：アプリとウィジェット間のデータ破損を防ぐため、バックアップ付きの安全な書き込み方式を採用しています。",
                "<b>診断ログ（任意）</b>：時刻・更新回数・エラーコードのみ端末内に記録します。メモ本文や名前は一切含まれません。",
            ],
            "zh": [
                "<b>双人房间同步（pane.xfapps.uk）</b>：仅同步精简手写笔迹、短附言、实时状态、共享日程与双人共享会员状态；服务日志仅记状态码与耗时，绝不记录便签正文或昵称。",
                "<b>免装网页版链接</b>：仅持有高熵随机链接的另一方可在安卓等浏览器中打开查看与回复，无需下载安装。",
                "<b>本机防损毁存储</b>：使用原子写入与本地备份机制，防止意外强杀或跨进程读取损坏数据。",
                "<b>隐私安全诊断日志（可选）</b>：仅在本机记录时间戳、刷新配额计数与状态码，绝不含正文与姓名。",
            ],
        },
        "delete": {
            "en": "Tap Pair > Unpair inside the app to delete the shared room and its synced notes, statuses, and events from pane.xfapps.uk immediately. Deleting the app removes all local data.",
            "ja": "アプリ内の「ペア」＞「ペアを解除」をタップすると、pane.xfapps.uk上の共有ルームと同期データをすぐ削除できます。アプリを削除すると端末内のデータもすべて消去されます。",
            "zh": "在 App 内点击「配对 → 解除配对」即可立即删除 pane.xfapps.uk 上的房间与全部云端同步数据；卸载 App 即可清除本机数据。",
        },
        "purchase": {
            "en": "Subscriptions and one-time unlocks are handled by Apple through the App Store. One PairPane Plus purchase unlocks both partners in the same room. Subscriptions auto-renew unless cancelled at least 24 hours before renewal in iPhone Settings > Apple Account > Subscriptions.",
            "ja": "サブスクリプションおよび買い切りの決済はすべてAppleのApp Storeが処理します。ペアペインPlusはどちらか1人の購入で、同じルームのふたりとも解放されます。自動更新は期間終了の24時間前までにiPhoneの「設定」＞Apple Account＞サブスクリプションから解約できます。",
            "zh": "订阅与一次买断均由苹果 App Store 处理，同一房间内一人开通双方自动共享会员权益。订阅会在周期结束前 24 小时自动续费，随时可在 iPhone「设置」＞Apple Account＞「订阅」中管理或取消。",
        },
        "faq": {
            "en": [
                ("Does my partner also need to pay?", "No. One PairPane Plus membership unlocks both partners in the same paired room."),
                ("My partner uses Android. Can we still use PairPane?", "Yes. Share your room's browser link from Pair > Share Browser Link. They can draw notes, update status, and view countdowns in any browser with no app install."),
                ("Why do Live Activities stop after 8 hours?", "iOS limits active Live Activities to 8 hours. PairPane keeps the exact same note visible on your Home Screen Widget automatically."),
                ("How do I restore purchases or cancel?", "Tap Restore Purchases in Pair settings. To manage or cancel a subscription, open iPhone Settings > Apple Account > Subscriptions."),
            ],
            "ja": [
                ("相手も課金する必要がありますか？", "いいえ。同じルーム内でどちらか1人がペアペインPlusに加入すれば、ふたりとも追加料金なしで使えるようになります。"),
                ("相手がAndroidでも使えますか？", "はい。「ペア」＞「ブラウザ版リンクを共有」で専用リンクを送ると、インストール不要のブラウザから手書きメモの送受信や予定の確認ができます。"),
                ("ライブアクティビティが8時間で終わるのはなぜですか？", "iOSの仕様で最大8時間までのためです。時間が来たら同じ内容をホーム画面ウィジェットへ引き継いで表示を続けます。"),
                ("購入の復元や解約はどこからできますか？", "「ペア」画面の「購入を復元」から復元できます。解約はiPhoneの「設定」＞Apple Account＞サブスクリプションからいつでも行えます。"),
            ],
            "zh": [
                ("对方也需要另外花钱开通会员吗？", "不需要。同一个房间内只要有一人开通 PairPane Plus，另一方会自动共享全部会员权益。"),
                ("一方用苹果、一方用安卓可以一起用吗？", "可以。在「配对」页把免装网页版链接发给对方，安卓手机打开浏览器就能看便签、画回复、切状态和看倒数日，不用安装 App。"),
                ("为什么实时活动满 8 小时会自动结束？", "这是苹果 iOS 系统的硬性上限。PairPane 会提前提示，并将同一张窗格无缝转交桌面小组件常驻展示。"),
                ("怎么恢复购买或取消订阅？", "换机后在「配对」页点击「恢复购买」即可。取消订阅请打开 iPhone「设置」＞Apple Account＞「订阅」。"),
            ],
        },
    },
}

T = {
    "privacy": {"en": "Privacy Policy", "ja": "プライバシーポリシー", "zh": "隐私政策", "ko": "개인정보 처리방침"},
    "support": {"en": "Support", "ja": "サポート", "zh": "技术支持", "ko": "지원"},
    "summary_h": {"en": "In short", "ja": "概要", "zh": "简要说明", "ko": "요약"},
    "summary": {
        "en": "{app} does not collect, store or share any personal data. There are no accounts, no servers, no analytics, no ads and no tracking. Everything you enter stays on your iPhone.",
        "ja": "{app} は個人データを収集・保存・共有しません。アカウント、サーバー、分析ツール、広告、トラッキングは一切ありません。入力した内容はすべてあなたの iPhone の中にとどまります。",
        "zh": "{app} 不收集、不保存、不分享任何个人数据。没有账号、没有服务器、没有统计分析、没有广告、没有追踪。你输入的内容都只留在你的 iPhone 上。",
    },
    "uses_h": {"en": "What the app uses on your iPhone", "ja": "端末内で使う機能", "zh": "App 在你的 iPhone 上使用的功能", "ko": "iPhone에서 사용하는 기능"},
    "uses_note": {
        "en": "Each permission is asked only when you first use the feature, and you can change it any time in Settings.",
        "ja": "各許可はその機能を初めて使うときにだけ求め、「設定」アプリからいつでも変更できます。",
        "zh": "每项权限只在你第一次使用该功能时询问，之后可以随时在“设置”里更改。",
        "ko": "각 권한은 해당 기능을 처음 사용할 때만 요청하며, 설정 앱에서 언제든지 바꿀 수 있어요.",
    },
    "purchase_h": {"en": "Purchases", "ja": "購入について", "zh": "购买", "ko": "구입"},
    "purchase": {
        "en": "The one-time unlock is processed by Apple through the App Store. We never receive your payment details or Apple Account information.",
        "ja": "買い切りのアンロックは App Store を通じて Apple が処理します。支払い情報や Apple アカウントの情報を私たちが受け取ることはありません。",
        "zh": "一次性解锁由 Apple 通过 App Store 处理。我们不会收到你的付款信息或 Apple 账户信息。",
    },
    "delete_h": {"en": "Storage and deletion", "ja": "保存と削除", "zh": "存储与删除", "ko": "저장과 삭제"},
    "delete": {
        "en": "Your data is stored only on your iPhone. Deleting the app removes all of it.",
        "ja": "データはあなたの iPhone の中だけに保存されます。アプリを削除するとすべて消去されます。",
        "zh": "你的数据只存在你的 iPhone 上，删除 App 即全部清除。",
    },
    "kids_h": {"en": "Children", "ja": "お子さまについて", "zh": "儿童", "ko": "어린이"},
    "kids": {
        "en": "Because the app collects no personal data, it collects none from children either.",
        "ja": "本アプリは個人データを収集しないため、お子さまの個人データも収集しません。",
        "zh": "本 App 不收集任何个人数据，因此也不会收集儿童的个人数据。",
    },
    "changes_h": {"en": "Changes", "ja": "変更について", "zh": "政策变更", "ko": "변경 사항"},
    "changes": {
        "en": "If this policy changes, the new version will be posted on this page with a new date.",
        "ja": "このポリシーを変更する場合は、このページに新しい日付とともに掲載します。",
        "zh": "如本政策有变更，会在本页发布新版本并更新日期。",
        "ko": "이 방침이 바뀌면 새 날짜와 함께 이 페이지에 게시할게요.",
    },
    "contact_h": {"en": "Contact", "ja": "お問い合わせ", "zh": "联系我们", "ko": "문의"},
    "contact": {
        "en": "Questions or feedback: ",
        "ja": "ご質問・ご意見：",
        "zh": "问题或反馈：",
        "ko": "질문이나 의견: ",
    },
    "faq_h": {"en": "Common questions", "ja": "よくある質問", "zh": "常见问题", "ko": "자주 묻는 질문"},
    "faq": {
        "en": [("I bought the unlock, but the app is still locked.", "Open Settings in the app and tap Restore Purchases, using the same Apple Account you bought with."),
               ("Will I lose my data if I change iPhone?", "Data is stored on your iPhone. Moving to a new iPhone with an iCloud or computer backup restores it.")],
        "ja": [("購入したのにロックが解除されません。", "アプリの「設定」で「購入を復元」をタップしてください。購入時と同じ Apple アカウントを使ってください。"),
               ("機種変更するとデータは消えますか？", "データは iPhone の中に保存されています。iCloud またはパソコンのバックアップから新しい iPhone に移行すると引き継げます。")],
        "zh": [("已经购买了，但 App 还是没有解锁。", "在 App 的“设置”里点“恢复购买”，并确保使用的是购买时的同一个 Apple 账户。"),
               ("换手机后数据会丢吗？", "数据保存在 iPhone 本机。用 iCloud 或电脑备份迁移到新 iPhone 即可保留。")],
    },
    "email_us": {"en": "Email us", "ja": "メールで問い合わせる", "zh": "发邮件联系", "ko": "이메일로 문의하기"},
    "reply": {"en": "We usually reply within a few days.", "ja": "通常、数日以内に返信します。", "zh": "我们通常会在几天内回复。", "ko": "보통 며칠 안에 답장드려요."},
    "apps": {"en": "Apps", "ja": "アプリ", "zh": "App", "ko": "앱"},
}

CSS = """
:root{--bg:#fafaf9;--text:#1c1c1e;--muted:#6b6b70;--line:#e5e5e7;--accent:#c4553a}
@media (prefers-color-scheme:dark){:root{--bg:#161618;--text:#f2f2f4;--muted:#9a9aa0;--line:#2c2c30;--accent:#ef8a6d}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 -apple-system,BlinkMacSystemFont,"Hiragino Sans","PingFang SC",sans-serif}
main{max-width:680px;margin:0 auto;padding:32px 16px 64px}
nav{display:flex;gap:16px;flex-wrap:wrap;font-size:14px;margin-bottom:24px}
a{color:var(--accent)}h1{font-size:28px;line-height:1.3;margin:0 0 4px}h2{font-size:18px;margin:28px 0 8px}
section.lang{border-top:1px solid var(--line);padding-top:24px;margin-top:32px}section.lang:first-of-type{border-top:0;margin-top:0;padding-top:0}
.muted{color:var(--muted);font-size:14px}ul{padding-left:20px}li{margin:6px 0}
.btn{display:inline-block;padding:10px 18px;border-radius:10px;background:var(--accent);color:#fff;text-decoration:none;font-weight:600}
"""


def page(title, body, lang="en", extra_css=""):
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><style>{CSS}{extra_css}</style></head>
<body><main>{body}</main></body></html>
"""


def lang_nav(langs=LANGS):
    return "<nav>" + "".join(f'<a href="#{c}">{n}</a>' for c, n in langs) + "</nav>"


def privacy(key, app):
    langs = app.get("langs", LANGS)
    parts = [lang_nav(langs)]
    for c, _ in langs:
        name = app["name"][c]
        updated = app.get("updated", UPDATED)[c]
        summary = app.get("summary", T["summary"])[c].format(app=name)
        uses = "".join(f"<li>{u}</li>" for u in app["uses"][c])
        purchase = app.get("purchase", T["purchase"])[c]
        delete = app.get("delete", T["delete"])[c]
        kids = app.get("kids", T["kids"])[c]
        banner_block = ""
        if "privacy_banner" in app:
            b = app["privacy_banner"][c]
            banner_block = f'<p class="muted" style="padding:12px 14px;border:1px solid var(--line);border-radius:10px;margin:16px 0">{b}</p>\n'
        safety_block = ""
        if "safety" in app:
            safety_block = f"<h2>{app['safety_h'][c]}</h2><p>{app['safety'][c]}</p>\n"
        parts.append(f"""<section class="lang" id="{c}" lang="{'zh-Hans' if c == 'zh' else c}">
<h1>{name} — {T['privacy'][c]}</h1><p class="muted">{updated}</p>
{banner_block}<h2>{T['summary_h'][c]}</h2><p>{summary}</p>
<h2>{T['uses_h'][c]}</h2><ul>{uses}</ul><p>{T['uses_note'][c]}</p>
<h2>{T['purchase_h'][c]}</h2><p>{purchase}</p>
<h2>{T['delete_h'][c]}</h2><p>{delete}</p>
{safety_block}<h2>{T['kids_h'][c]}</h2><p>{kids}</p>
<h2>{T['changes_h'][c]}</h2><p>{T['changes'][c]}</p>
<h2>{T['contact_h'][c]}</h2><p>{T['contact'][c]}<a href="mailto:{EMAIL}">{EMAIL}</a></p>
</section>""")
    return page(f"{app['name']['en']} — Privacy Policy", "".join(parts))


def support(key, app):
    langs = app.get("langs", LANGS)
    parts = [lang_nav(langs)]
    for c, _ in langs:
        faq_items = app.get("faq", T["faq"])[c]
        faq = "".join(f"<h2>{q}</h2><p>{a}</p>" for q, a in faq_items)
        banner_block = ""
        if "site_banner" in app:
            b_text, b_cta, b_url = app["site_banner"][c]
            banner_block = f'<div style="padding:14px 16px;border:1px solid var(--line);border-radius:12px;margin:16px 0"><p style="margin:0 0 10px">{b_text}</p><p style="margin:0"><a class="btn" href="{b_url}">{b_cta}</a></p></div>\n'
        download_block = ""
        if "download_box" in app:
            dh, ddesc, dmac, dmac_url, dwin, dwin_url, dtip = app["download_box"][c]
            download_block = (
                f'<div class="download-box">\n<h2>{dh}</h2>\n<p class="muted">{ddesc}</p>\n'
                f'<div class="btn-row">\n<a class="btn" href="{dmac_url}">{dmac}</a>\n'
                f'<a class="btn btn-secondary" href="{dwin_url}">{dwin}</a>\n</div>\n'
                f'<p class="muted">{dtip}</p>\n</div>\n'
            )
        safety_block = ""
        if "safety" in app:
            safety_block = f"\n<h2>{app['safety_h'][c]}</h2><p>{app['safety'][c]}</p>"
        parts.append(f"""<section class="lang" id="{c}" lang="{'zh-Hans' if c == 'zh' else c}">
<h1>{app['name'][c]} — {T['support'][c]}</h1><p>{app['desc'][c]}</p>
{banner_block}<p><a class="btn" href="mailto:{EMAIL}?subject={html.escape(app['name']['en'])}">{T['email_us'][c]}</a></p>
<p class="muted">{EMAIL} · {T['reply'][c]}</p>
{download_block}{faq}{safety_block}
<p><a href="privacy/">{T['privacy'][c]}</a></p>
</section>""")
    extra_css = ""
    if "download_box" in app:
        extra_css = (
            ".btn-secondary{background:transparent;color:var(--accent);border:1px solid var(--accent)}\n"
            ".btn-row{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0 8px}\n"
            ".download-box{border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:20px 0}\n"
            ".download-box h2{margin:0 0 6px;font-size:16px}\n"
            ".download-box p{margin:6px 0}\n"
        )
    return page(f"{app['name']['en']} — Support", "".join(parts), extra_css=extra_css)


def index():
    items = "".join(
        f"<li><a href=\"{k}/\">{a['name']['ja']} / {a['name']['en']} / {a['name']['zh']}</a> · <a href=\"{k}/privacy/\">Privacy</a></li>"
        for k, a in APPS.items())
    return page("Apps", f"<h1>Apps</h1><ul>{items}</ul><p class=\"muted\"><a href=\"mailto:{EMAIL}\">{EMAIL}</a></p>")


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(text)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    for k, a in APPS.items():
        write(f"{k}/index.html", support(k, a))
        write(f"{k}/privacy/index.html", privacy(k, a))
    write("index.html", index())
    print("ok")
