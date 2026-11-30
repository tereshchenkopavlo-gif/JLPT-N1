# GitHub Actions · звірка 30 листопада 2026

REST Contents API, каталог .github/workflows. Початкові кількості: main 88, work/c11-final-audit 92, work/context-coverage 90, work/independent-queue 86. Це кількість конфігурацій у відповідних гілках, включно з успадкованими історичними.

- Чинні перевірки: JLPT N1 data checks, Independent review receipts, Stable integration regression, Study tab mobile regression. Попередні успішні браузерні прогони 46377168950 та 46377170270 збережено.
- У main серед push-перевірок без обмежень одночасно за гілкою та шляхом знайдено загальну data-check і три історичні v130/v131. Останні прибрано з main після перевірки наявності обох HTML і аудитів. Data-check збережено. Решту історичних перевірок із вузькими тригерами залишено.
- Успадкована v178 давала помилку навіть у черзі IR. Прибрано копії з трьох активних робочих гілок. Історія збережена.
- У IR37 та IR38 відновлено канонічний порядок SHA в реєстрі. IR34 проходить перевірку за точними прикладами із зафіксованого v230, оскільки його вузький пакет містить вправи без повних карток. Локально перевірено чергу, 342 записи приймального реєстру та preflight 87 випадків. [Independent review receipts · success](https://github.com/tereshchenkopavlo-gif/JLPT-N1/actions/runs/46387440694).

Кандидат стабільного N1 чекає фізичної перевірки за [актуальним handoff](https://github.com/tereshchenkopavlo-gif/JLPT-N1/blob/work/c11-final-audit/completion/stable-candidate/PHYSICAL-HANDOFF.md). Контекстне навчання продовжується від реєстру повторного використання 779ca6d0 у work/context-coverage.
