# Наскрізний реєстр повторного використання

Основа e1d94650. Перевірено 83 історичні HTML за Git blob, зіставлено з авторськими рішеннями review-register.csv. Для C12 також зіставлено прийняті партії з точними чернетками. Реєстр обліковує матеріал по ID і позиції, окремо від незалежного приймання та статусу випуску.

- 7827 пар приклад–переклад на 3783 словникових і 130 граматичних картках. Пілот v153 входить у цю кількість.
- 228 збережених наборів вправ із незмінним payload і даними відповідної картки. До комбінованої симуляції включено лише meaning-вправи.
- 35 повноцінних текстів із точним збігом прийнятої чернетки. Мікротекстів у звірених джерелах не зараховано.
- Окремо позначено 114 словникових записів, 42 meaning-набори й 23 тексти, які не вдалося зіставити цим проходом. Усередині банку залишаються й матеріали без авторського рішення в реєстрі.

Для відтворення завантажте Git tree recursive для e1d94650 у файл tree, completion/review-register.csv у review-register.csv, snapshots.txt у каталог archive за вказаними іменами файлів, reading-drafts.txt у drafts за іменем каталогу партії з розширенням .json. Потім виконайте `python inventory.py . JLPT_N1_ukrainian_reading_v229_C12ab_Study.html archive > inventory.json`.

На індексі з попередніми 6 підтвердженими зв’язками 120 синтетичних сесій дали 118/1200 позицій у повних текстах за фіксованого складу та 127/1200 після адаптації. Комбінована модель дала 127 повним текстом, 36 вправою, 1006 прикладом і 31 позицію без зіставленого контексту. Ці 31 позиція визначають чергу звірки, а не кількість нових текстів. У режимі від тексту після включення попередніх зв’язків матеріал для передчитання мають 87/120 середніх і 46/80 довгих. Це синтетична оцінка без персональної історії.

Наступне: окремі незалежні пакети, ранні тексти без однозначної версії у CSV, розбіжні поля та зворотна вибірка для пошукових правил. Рушій і main не змінено.

## Незалежні докази для читання — 2 грудня 2026

Кандидат з артефакту 15351173927, SHA-256 `a6b234771c97c53e19a25ccabb73ef0239ac5d8b008bce089bfbf68639ff14af`. Для обох повних текстів збіглися всі 12 хешів полів IR20. Для пояснення першого питання другого тексту окремо збігся хеш IR26. Відтворення: SHA-256 UTF-8 результату Python `json.dumps(field, ensure_ascii=False, sort_keys=True)`.

| ID у реєстрі читання | Доказ незалежного приймання |
|---|---|
| m-c12-20261123-22 | IR20, шість полів |
| m-c12-20261123-23 | IR20, шість полів із винятком для `questions[0].explain`, який покриває IR26 |

Докази додаються до тих самих ID, що й авторське приймання C12 batch14. При зведенні реєстру враховувати кожен текст один раз. Приріст цього проходу — два тексти з підтвердженою переносимістю незалежного приймання. Нових карток, пар приклад–переклад або зв’язків індексу не додано. Наступна партія — інші рішення щодо читання, які містять явні хеші прийнятих полів.

### Пакетна звірка повних текстів C12

На тому самому HTML перевірено 17 записів із п’яти актів приймання. Для кожного тексту SHA-256 канонічного JSON полів `id`, `title`, `ja`, `uk`, `contextNotes`, `questions` збігся з `fields_sha256`. Використано той самий спосіб серіалізації Python, що й вище. У реєстрі повторного використання ці докази прив’язано до наявних ID, щоб авторський та незалежний висновки не подвоювали кількість текстів.

| ID | Пакет | Акт приймання |
|---|---|---|
| m-c12-20261123-24 | IR-20261123-21 | [IR21-IR25-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR21-IR25-closure.json) |
| m-c12-20261123-25 | IR-20261123-21 | [IR21-IR25-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR21-IR25-closure.json) |
| m-c12-20261124-26 | IR-20261124-22 | [IR21-IR25-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR21-IR25-closure.json) |
| m-c12-20261124-27 | IR-20261124-22 | [IR21-IR25-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR21-IR25-closure.json) |
| m-c12-20261124-28 | IR-20261124-23 | [IR21-IR25-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR21-IR25-closure.json) |
| m-c12-20261124-29 | IR-20261124-23 | [IR21-IR25-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR21-IR25-closure.json) |
| l-c12-20261124-30 | IR-20261124-24 | [IR21-IR25-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR21-IR25-closure.json) |
| l-c12-20261124-31 | IR-20261124-25 | [IR21-IR25-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR21-IR25-closure.json) |
| l-c12-20261125-33 | IR-20261125-28 | [IR28-IR29-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR28-IR29-closure.json) |
| l-c12-20261125-34 | IR-20261125-29 | [IR28-IR29-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261125/IR28-IR29-closure.json) |
| l-c12-20261125-35 | IR-20261125-30 | [IR30-IR32-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261126/IR30-IR32-closure.json) |
| l-c12-20261126-36 | IR-20261126-31 | [IR30-IR32-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261126/IR30-IR32-closure.json) |
| l-c12-20261126-37 | IR-20261126-32 | [IR30-IR32-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261126/IR30-IR32-closure.json) |
| l-c12-20261126-38 | IR-20261126-33 | [IR33-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261126/IR33-closure.json) |
| l-c12-20261122-18 | IR-20261122-12 | [IR12-IR13-IR16-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261123/IR12-IR13-IR16-closure.json) |
| l-c12-20261122-19 | IR-20261122-13 | [IR12-IR13-IR16-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261123/IR12-IR13-IR16-closure.json) |
| l-c12-20261122-20 | IR-20261122-16 | [IR12-IR13-IR16-closure.json](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261123/IR12-IR13-IR16-closure.json) |

Приріст незалежно підтверджених записів читання в цьому реєстрі — 17, разом із попереднім проходом — 19. Нових зв’язків індексу й карток немає. Далі звірити акти з частковим обсягом перевірки за окремими полями.

### Окремі поля IR14–IR19 і повний текст IR27

На тому самому інтеграційному HTML із SHA-256 `a6b234771c97c53e19a25ccabb73ef0239ac5d8b008bce089bfbf68639ff14af` зіставлено контрольні суми за ID та полем.

| ID | Доказ | Обсяг перенесення |
|---|---|---|
| l-c12-20261121-13 | IR14-closure.json | Тільки `questions[1]`. Збіг SHA-256 прийнятого питання. |
| l-c12-20261122-21 | IR14-IR18-IR19-release-check.json | IR18, тільки `uk`. Збіг SHA-256 перекладу. |
| l-c12-20261125-32 | IR27-closure.json | Повний текст і три питання. Збіг `fields_sha256`. |

IR19 лишається відкритим для перенесення: `m-c12-20261122-20` відсутній у банку цього HTML. Підсумок підтвердженої переносимості незалежного приймання — 20 повних текстів і два часткові записи за окремими ID. Кожен ID обліковується один раз. Далі зіставити решту актів із текстами та використати звірені матеріали під час оновлення офлайн-симуляції.

### Повні тексти IR11

Для трьох текстів `m-c12-20261122-15`, `m-c12-20261122-16` і `m-c12-20261122-17` та їхніх шести питань збіглися всі три `fields_sha256` з [акта IR11](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/independent-queue/completion/independent/adjudications/20261122/IR11-closure.json). Звірено на HTML з артефакту 15351173927, SHA-256 `a6b234771c97c53e19a25ccabb73ef0239ac5d8b008bce089bfbf68639ff14af`. Записи прив’язано до чинних ID читання. Разом підтверджено перенесення незалежного приймання для 23 повних текстів і двох часткових записів. Наступний крок — застосувати разом усі звірені докази та актуальний індекс ручного Work-чату у відтворюваній офлайн-симуляції.

### Офлайн-прогін читання після оновлення зв’язків — 2 грудня 2026

HTML артефакту 15351173927, SHA-256 `a6b234771c97c53e19a25ccabb73ef0239ac5d8b008bce089bfbf68639ff14af`. До результату `scan.cjs` застосовано 31 зв’язок із `links.json` на `eb82eff`. Перевірено унікальність ID пари, точну однократну присутність цитати та відсутність дубля з початковим підтвердженням. Далі `refine.cjs` із тим самим детермінованим складом 120 сесій. Окремий прогін обмежував `byText` 23 повними текстами з підтвердженим перенесенням незалежного приймання. Обидва прогони використовували лише підтверджені контекстні зв’язки.

| Набір текстів | Фіксовані сесії | Адаптація двох позицій | Тексти з матеріалом для передчитання |
|---|---:|---:|---:|
| Усі 200 | 119/1200 | 128/1200 | 138/200 |
| 23 з перенесеним незалежним прийманням | 7/1200 | 8/1200 | 4/23 |

Показники описують цей індекс і синтетичні сесії. Приклади, вправи й мікротексти в цей прогін не підключено. Ширший реєстр прикладів та вправ прив’язаний до HTML з іншим SHA-256. Наступна дія — прогін на точному опублікованому HTML разом із цим реєстром або перевірене перенесення реєстру на інтеграційний HTML. Кандидат випуску та рушій добору залишаються без змін.

### Комбінований прогін на опублікованому HTML — 2 грудня 2026

HTML з артефакту 15347696134 побайтово відповідає джерелу реєстру (SHA-256 `1218cdd41645dfaa7d8e87f719ff3593f70744812bc1ce753183def7465415c3`). До індексу застосовано 31 зв’язок із `links.json` на `688efc5`, з перевіркою цитат за текстом. Для `refine.cjs` використано всі ID з `reuse-inventory.json#example`, а з `exercise` лише meaning-ключі (перетворення `v_<ID>` на `v:<ID>`). Мікротекстів у реєстрі немає. Використано 120 детермінованих синтетичних сесій.

| Джерело контексту | Позиції |
|---|---:|
| Повний текст після адаптації | 128 |
| Прийнята meaning-вправа | 37 |
| Прийнятий приклад із перекладом | 1004 |
| Мікротекст | 0 |
| Без зіставленого контексту | 31 |

Сума 1200 позицій, комбіноване покриття 1169/1200 (97,4%). Повні тексти без адаптації покривають 119/1200. Матеріал для передчитання є у 138 із 200 текстів. Синтетичний прогін не оцінює запам’ятовування. 31 пропуск — повтори позицій у цих сесіях, які слід звести за ID перед дослідженням потреби в нових матеріалах.
