# N1 · кандидат для фізичного приймання

Актуальний повний автономний HTML — `integrated.html` в артефакті `stable-integration-candidate` успішного [прогону Chromium](https://github.com/tereshchenkopavlo-gif/JLPT-N1/actions/runs/46363751413). SHA-256 `a6b234771c97c53e19a25ccabb73ef0239ac5d8b008bce089bfbf68639ff14af`. Збірка містить 学習・復習 і прийняті переклади IR37–IR38. Попередній HTML у цій папці лишається історичним кандидатом.

[Завантажити ZIP кандидата](https://github.com/tereshchenkopavlo-gif/JLPT-N1/actions/runs/46363751413/artifacts/15351173927). 5 грудня 2026 скачаний ZIP успішно пройшов перевірку цілісності. Його SHA-256 `d9d54fabe2245185ff61e2fc259c7b6cc2ee161c05eb36f248043aaf8a1071e7`, SHA-256 розпакованого `integrated.html` збігся із зазначеним вище. Для C16 відкривайте розпакований HTML, а в журналі вказуйте ID артефакту 15351173927.

На фізичних Android і Windows виконайте [три кроки для інтеграційного кандидата](../PHYSICAL_DEVICE_TEST_PLAN.md#мінімальне-фізичне-приймання-інтеграційного-кандидата). Почніть з одного невеликого синтетичного backup в ізольованому сховищі. Зафіксуйте окремий результат на кожному пристрої. Для перевірки імпорту використовуйте [опублікований базовий HTML 学習・復習](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/e1d94650a1beed0b86c6c2e78f1ffd74018f4b94/JLPT_N1_ukrainian_reading_v229_C12ab_Study.html). Спочатку збережіть незмінну резервну копію реального прогресу. Під час перевірки використовуйте окремий профіль або тестову копію. Для кожного пристрою зазначайте версії ОС і браузера, спосіб відкриття файла та фактичний результат кожного сценарію.

У кандидатові 3914 карток у каталозі, 3897 слів у сесіях, 130 граматичних конструкцій і 120/80 текстів. Перевірте, що відкладена картка ID1510 відкривається в каталозі, а її збережена оцінка залишається в експорті. Результати фізичного приймання: Android — not_run, Windows — not_run. Автоматизовані докази попередньої збірки у [backup-results.json](backup-results.json), [full-pools.json](full-pools.json) та [results.json](results.json).

## Відновлення доступу до кандидата · 11 грудня 2026

Якщо адреса завантаження, скопійована раніше, перестала працювати, відкрийте [сторінку прогону](https://github.com/tereshchenkopavlo-gif/JLPT-N1/actions/runs/46363751413) під своїм обліковим записом GitHub і виберіть `stable-integration-candidate` в Artifacts. За метаданими GitHub артефакт 15351173927 ще доступний і має строк зберігання до 28 лютого 2027 року. Цілісність наявного ZIP перевірено через `unzip -t`. Розпакований HTML має SHA-256, зазначений на початку документа.

Якщо артефакт недоступний, точний `integrated.html` відтворюється з GitHub. Виконайте команду з кореня копії репозиторію на [знімку 25e9880](https://github.com/tereshchenkopavlo-gif/JLPT-N1/tree/25e9880157b773b0de16c9235a4d3f252764c498). Потрібні Python і Node.js. Вхідні два HTML і `rename.py` зафіксовано в [командах збірки](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/25e9880157b773b0de16c9235a4d3f252764c498/.github/workflows/stable-integration.yml).

```sh
prefix=https://raw.githubusercontent.com/tereshchenkopavlo-gif/JLPT-N1
curl -fsSL "$prefix/e1d94650a1beed0b86c6c2e78f1ffd74018f4b94/JLPT_N1_ukrainian_reading_v229_C12ab_IR14.html" -o base.html
curl -fsSL "$prefix/e1d94650a1beed0b86c6c2e78f1ffd74018f4b94/JLPT_N1_ukrainian_reading_v229_C12ab_Study.html" -o study.html
curl -fsSL "$prefix/49e4047bf34d85e335742c35e7ce0e4bbe53605e/completion/context-coverage/rename.py" -o rename.py
python completion/stable-candidate/integrate.py base.html study.html rename.py integrated.html
```

Локальна збірка з тими самими даними та скриптами пройшла перевірку JavaScript. Побайтове порівняння відтвореного `integrated.html` із розпакованим кандидатом пройшло. За відновленої збірки в журналі C16 можна зазначити SHA-256 HTML і знімок джерел. Результати на фізичних Android і Windows ще очікуються.

### Готовий тестовий backup для C16

Для першого імпорту в кроці 2 використайте [c16-test-backup.json](c16-test-backup.json), вказаний у плані C16. Збережіть його через **Download raw file**. ID1510 має **S**, ID1509 має **G**, а розмір сесії — **12**. SHA-256 JSON — `8d5e614514adb4d01968d05fd2512e07de530ed9fcfea8691557467d2d79de21`. Якщо вже завантажили [c16-synthetic-backup.json](c16-synthetic-backup.json), він також придатний для перевірки. У ньому розмір сесії — **8**, а решта полів збігається. Його SHA-256 — `73689f114bdf4e546ae8d38753affdbda7d3743153a49b6aa7606a51ebfce7bf`. Зазначте в журналі, який файл використали.

Для кроку 3 змініть оцінку ID1509 і звірте її після повторного відкриття того самого HTML. Для перехресного імпорту використайте файл, експортований з першого фізичного пристрою. Імпортуйте синтетичний файл лише в окремому тестовому сховищі, оскільки імпорт замінює прогрес цього профілю.

[Короткий журнал C16](c16-physical-results-template.md) відповідає скороченому проходу на Android і Windows. Для фактичних результатів використайте його копію.

Обидва синтетичні файли сформовано штатним експортом опублікованого HTML і перевірено обробниками імпорту, повторного завантаження та експорту кандидата в Node з тестовими замінниками браузерних API. Записи про фактичні дії на Android і Windows ще очікуються.
