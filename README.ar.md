# توثيق البرمجيات والإصدارات

[English](README.md) · [تعليمات المهارة](skills/document-software-release/SKILL.md) · [رخصة MIT](LICENSE)

مهارة بصيغة [Agent Skills](https://agentskills.io/specification) تكتب وثائق التشغيل والإصدارات وتدقّقها بالرجوع إلى ملفات المشروع. تصلح لمكتبة أو أداة سطر أوامر أو إضافة أو خدمة، ولا تفترض استخدام Laravel أو GitHub أو وكيل بعينه.

## جرّبها على مشروعك

```text
دقّق متطلبات التشغيل في README بمقارنتها بملف الاعتماديات وإعدادات CI. اذكر كل تعارض ومسار الدليل من دون تعديل الملفات.
```

```text
اكتب دليل ترقية بالعربية من آخر إصدار منشور إلى الفرع الحالي. ميّز التغييرات غير المنشورة، وبيّن متى تكفي العودة للإصدار السابق ومتى يلزم استرجاع نسخة من البيانات.
```

أتح للوكيل المستودع المستهدف أو الملفات المعنية. في التدقيق يعيد قائمة ملاحظات؛ وعند طلب الكتابة يعدّل الوثائق المعنية أو يسلّم مسودة إذا كانت الملفات للقراءة فقط. توثيق إصدار لا يعني نشره.

## التثبيت

انسخ [مجلد المهارة](skills/document-software-release) كاملًا إلى مشروعك المستهدف، بما فيه المراجع والأيقونة. تأكّد من أن المسار النهائي هو:

| الوكيل | مسار ملف التعليمات داخل مشروعك |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `.agents/skills/document-software-release/SKILL.md` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/document-software-release/SKILL.md` |

افتح المشروع وجرّب أحد الطلبين أعلاه. في أي وكيل آخر يدعم هذه الصيغة، ضع المجلد نفسه في مسار المهارات الموثّق لذلك الوكيل. لا تحتاج المهارة إلى خادم MCP أو مفتاح API؛ ملف `agents/openai.yaml` اختياري للعرض فقط.

**للتثبيت بأداة [skills](https://github.com/vercel-labs/skills):** مع توفر Node.js، نفّذ `npx skills add . --list` من جذر مستودع المهارة. النتيجة المتوقعة مهارة واحدة باسم `document-software-release`. بعد نشر المصدر، استبدل `OWNER/REPO` باسم المالك والمستودع الفعليين، ثم نفّذ من **المشروع الذي تريد تثبيت المهارة فيه**:

```sh
npx skills add OWNER/REPO --skill document-software-release
```

لتحديد وكيل واحد، أضف إلى الأمر `-a cursor` أو `-a codex` أو `-a claude-code`.

## ما الذي أرفعه، وأين؟

انشر محتويات هذا المشروع في جذر مستودع GitHub مع إبقاء `skills/document-software-release/` كما هو. لا تكتفِ بوضع الملف المضغوط في المستودع؛ الأدلة تحتاج إلى قراءة ملف `SKILL.md` نفسه.

| الوجهة | الإجراء |
| --- | --- |
| [skills.sh](https://skills.sh/docs/faq) | شارك أمر التثبيت من المستودع العام. يعتمد الإدراج على عمليات التثبيت عبر الأداة، لا على رفع ZIP. |
| [agentskills.in](https://www.agentskills.in/) | اختر **Submit a repo** وقدّم رابط مستودع GitHub العام للفهرسة. |
| [SkillsMP](https://skillsmp.com/about) | أتح مجلد المهارة في مستودع GitHub عام؛ يجمع الدليل المهارات من المستودعات العامة. تحقّق من ظهورها لاحقًا. |
| [الرفع المخصص في Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | ارفع **حزمة المهارة ZIP** المبنية أدناه. يضيفها ذلك إلى حسابك، ولا ينشرها في دليل عام. |

**وصف مقترح للدليل:** مهارة لتوثيق البرمجيات والإصدارات بالعربية والإنجليزية، تراجع ملفات المشروع وتكتب منها أدلة التشغيل وسجلات التغيير وخطوات الترقية.  
**كلمات مفتاحية:** `agent-skills`، `software-documentation`، `release-notes`، `changelog`.

## بناء حزمة الرفع والتحقق منها

من جذر هذا المشروع، باستخدام Python 3 ومكتبته القياسية:

```sh
python tools/package_skill.py
python tools/package_skill.py --check dist/document-software-release.zip
```

ينتج الأمر الأول ملف `dist/document-software-release.zip` وفيه المجلد `document-software-release/` مباشرة. يفحص الأمر الثاني أسماء الملفات ومحتوياتها مقابل المصدر. لا تدخل أدلة المستودع أو أدوات البناء أو ملفات المراجعة المحلية في الحزمة.

## تشغيل المهارة كخادم MCP (اختياري)

يوفّر الخادم **قراءة** التعليمات والمرجعين، ولا يصل إلى مشروع المستخدم أو يعدّل ملفاته. تظهر ثلاثة موارد Markdown تحت `skill://document-software-release/`: ملف `SKILL.md` والمرجعان `references/project-documentation.md` و`references/releases-and-upgrades.md`. إذا لم يعرض العميل الموارد، استدعِ الأداة `get_guidelines` ومرّر إلى `document` إحدى القيم: `skill` (الافتراضية)، `project-documentation` أو `releases-and-upgrades`.

**تشغيل محلي عبر Python وstdio.** من جذر المستودع، أنشئ بيئة Python 3.12 بالأمر `py -3.12 -m venv .venv` على Windows أو `python3.12 -m venv .venv` على Linux وmacOS. فعّل البيئة بالأمر `.venv\Scripts\Activate.ps1` في PowerShell أو `. .venv/bin/activate` في صدفة POSIX، ثم نفّذ:

```sh
python -m pip install -r requirements.txt
python tests/smoke_mcp.py
```

النتيجة المنتظرة سطرا نجاح: `PASS stdio` و`PASS streamable-http`. في إعدادات عميل stdio، اجعل أمر التشغيل **المسار المطلق** لمفسّر Python داخل البيئة، واجعل الوسيط **المسار المطلق** إلى `server.py`. العميل هو من يشغّل العملية؛ تشغيل الملف يدويًا دون وسائط يجعله ينتظر رسائل البروتوكول.

**تشغيل عبر Docker وstdio.** على الجهاز الذي يشغّل عميل MCP، ابنِ الصورة أولًا:

```sh
docker build -t document-software-release:local .
```

أضف مدخل الخادم من [mcp.json](mcp.json) إلى إعدادات العميل الذي يستخدم صيغة `mcpServers`، مع الإبقاء على خوادمك الحالية. يشغّل هذا الإعداد الحاوية عبر الإدخال والإخراج القياسيين، من دون شبكة أو مجلد مشترك أو منفذ منشور. لاختباره بعد البناء، نفّذ `python tests/smoke_mcp.py --docker` من بيئة Python السابقة.

**خادم بعيد خاص.** فعّل بيئة Python **على الخادم** وشغّل الأمر الأول أدناه. **على جهاز العميل** شغّل الأمر الثاني بعد استبدال `USER@HOST` ببيانات اتصال SSH. أبقِ العمليتين قيد التشغيل واضبط عنوان خادم MCP في العميل على `http://127.0.0.1:18000/mcp`. لإنهاء الاتصال، أوقف النفق والخادم باستخدام Ctrl+C.

```sh
python server.py --transport streamable-http --port 8000
ssh -N -L 127.0.0.1:18000:127.0.0.1:8000 USER@HOST
```

يستمع HTTP على الجهاز المحلي فقط، ويتحقق SSH من هوية المتصل بالخادم البعيد. هذه الطريقة لا تنشر نقطة HTTP عامة على الإنترنت. [مرجع وسائل النقل في MCP](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports).

## التكاملات الاختيارية

- **إضافة Claude Code:** يعرّف [ملف الإضافة](.claude-plugin/plugin.json) المهارة الموجودة في `skills/` دون تشغيل خادم تلقائيًا. للتجربة من جذر المشروع شغّل `claude --plugin-dir .`. بعد النشر، نفّذ `claude plugin marketplace add OWNER/REPO` ثم `claude plugin install document-software-release@saddamalsalfi-release-skills`. يعرّف [ملف الفهرس](.claude-plugin/marketplace.json) إضافات مستودعك، لا إدراجًا في دليل رسمي.
- **قواعد Cursor:** عند استخدام قواعد المشروع، انسخ [ملف القاعدة](rules/document-software-release.mdc) إلى `.cursor/rules/` في المشروع المستهدف. هذا اختياري؛ التعليمات الكاملة تبقى داخل المهارة.
- **Glama:** يحدّد [glama.json](glama.json) حساب المشرف عند تقديم خادم MCP للدليل. وجوده لا يعني نشر الخادم أو اعتماده أو استضافته.

## تجهيز مستودع GitHub

```sh
python tools/package_skill.py --source
python tools/package_skill.py --source --check dist/document-software-release-source.zip
```

فك ضغط **document-software-release-source.zip** في نسخة عمل نظيفة من مستودعك، وضع المحتويات في الجذر مباشرةً، **بما فيها الملفات والمجلدات التي تبدأ بنقطة**. راجع الفروق قبل رفعها. لا تنقل مجلد العمل الأب أو البيئة المحلية أو `dist/`. يتضمن المستودع [فحص GitHub Actions](.github/workflows/check.yml) لبناء الحزمتين واختبار تشغيل Python وDocker. استخدم ZIP المهارة الصغير عند الرفع إلى عميل يقبل المهارات مباشرةً.
