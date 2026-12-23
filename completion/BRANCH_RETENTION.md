# Управління гілками JLPT N1 — 23 грудня 2026

Користувач погодив контрольоване архівування та очищення. Не переписувати історію, не вилучати матеріали чи докази аудиту. Ціль після завершення відкритих робіт — приблизно 5–10 постійних гілок; це не квота і не привід видаляти матеріали.

## Інвентаризація

Початково 141 гілка, з них main, 3 без унікальних комітів і 137 з відмінною історією. Під час повторної перевірки список уже містив 138 гілок: `work/v172-c10-followup`, `work/v184-c10-next-pending`, `work/v185-c10-next-pending` відсутні. Перед зникненням вони мали 0 комітів поза main. Причина та виконавець видалення в цьому сеансі не встановлені; повторно не видаляти. 

Нижче — 137 наявних non-main гілок, їхні вершини, початкове порівняння з main `cc3266ebfe48423fe90caaa0420c4d9e6432b87a` і статус. SHA отримано повторним порівнянням у зворотному напрямку; ahead/behind узгодилися. Це знімок, не дозвіл видаляти всі гілки. Перед будь-якою операцією повторити перевірку.

- ARCHIVE_REVIEW (111): історичні версійні гілки та C12 checkpoints без відкритого PR на момент перевірки. Потрібна перевірка опублікованого результату, залежностей і резервного тегу.
- HOLD_OPEN_PR (9): відкриті PR; не видаляти до окремого розгляду, збереження доказів та закриття/перенесення PR. Старі verification-only PR не зливати цілком.
- HOLD_SPECIAL (17): решта спеціалізованих гілок, у тому числі активні. Не видаляти без окремого рішення.

## Порядок очищення (одноразове погоджене завдання)

1. Проводити партіями, лише коли доступний автентифікований Git із правом запису. Без нового розкладу чи workflow; не послаблювати перевірки та не переривати приймання C16. Власник завдання — автоматизація в межах наявного графіка; ручний чат не видаляє паралельно. Якщо доступу немає, зафіксувати блокування один раз і продовжити свої задачі.
2. Захистити main, work/c11-final-audit, work/context-coverage, work/independent-queue, work/id1510-verified-release, work/c11-last17, усі v229–v231 та інші гілки з незавершеними доказами. Врахувати відкриті PR, активні/очікувані Actions, підготовку стабільного кандидата, джерела reuse-inventory та посилання в скриптах, workflows, AGENTS, PARALLEL_WORK, чергах і документації. Історичне посилання не прирівнювати до runtime-залежності: або зберегти доступ через точний SHA/тег, або залишити гілку. Сканувати чинні main і активні гілки, не тільки main.
3. Для кожної ARCHIVE_REVIEW підтвердити завершення опублікованого випуску/партії в main, наявність повного HTML, звіту та необхідних поіменних доказів або чітко задокументувати їх збереження через архівний тег. Якщо завершеність, незалежна рецензія, залежність або історія невизначені — HOLD. Не зараховувати аудит за фактом архівування. Не видаляти відкриті PR, не закривати їх масово.
4. Повторно звірити актуальні SHA гілки та main, відкриті PR і запуск workflow. Якщо вершина змінилась проти знімка — нова перевірка, не автоматичне видалення. Створити незмінний тег `archive/2026-12-23/<назва-гілки>` на точному HEAD для кожної погодженої до видалення гілки; не перезаписувати наявний тег. Через `git ls-remote --tags origin` перевірити рівність SHA віддаленого тегу і HEAD. Зафіксувати це в окремому журналі до видалення. У разі будь-якої розбіжності зупинитись.
5. Видаляти тільки конкретну перевірену гілку з умовою незмінності її HEAD (lease на видалення, не force-push для переписування комітів). Приклад після всіх перевірок: `git push --force-with-lease=refs/heads/BRANCH:EXPECTED_SHA origin :refs/heads/BRANCH`. Перевірити, що гілка відсутня, а тег доступний і вказує на очікуваний SHA; у журналі зафіксувати підтверджений результат. Відновлення: `git push origin refs/tags/ARCHIVE_TAG:refs/heads/BRANCH` тільки якщо гілки з такою назвою немає. Не видаляти архівні теги.
6. Після партії оновити журнал, перелічити решту HOLD і кількість гілок; не чіпати активні файли чи артефакти. Якщо потрібна окрема зміна активного workflow, розглянути її незалежно.

## Постійне правило

Використовувати чинні робочі гілки замість створення гілки на кожну партію, якщо ізоляція не потрібна. Нова тимчасова гілка має мати власника, призначення, умову завершення й умову збереження. Після випуску звірити PR, опубліковані матеріали, залежності та резервний тег, після чого видалити лише погоджені безпечні checkpoints. Не видаляти гілки другого процесу без узгодженої передачі. Ні зміна кількості гілок, ні тег не є мовним чи технічним прийманням.

## Реєстр наявних non-main гілок

| Гілка | HEAD (знімок) | Ahead main | Behind main | Статус |
|---|---|---:|---:|---|
| `work/c11-final-audit` | `767376a48652471426bbb5757cce7c3dfcdb49d8` | 54 | 11 | HOLD_SPECIAL |
| `work/c11-last17` | `f54c29df292bdab76c0e3af94f649ed9f865556c` | 2 | 20 | HOLD_SPECIAL |
| `work/c12-batch2-checkpoint` | `645fad001fdc6139111b3a9c186ff823eafab458` | 4 | 51 | ARCHIVE_REVIEW |
| `work/c12-batch3-checkpoint` | `0a56bda00e6cfac0a5fd5b61f5874426fc664496` | 3 | 47 | ARCHIVE_REVIEW |
| `work/c12-batch4-checkpoint` | `71d5d96071eea692e615015117d01bdcff97c1ff` | 3 | 46 | ARCHIVE_REVIEW |
| `work/c12-batch5-checkpoint` | `984f860c3e0a85bf3556439b0bbc16fd0c4d3719` | 1 | 45 | ARCHIVE_REVIEW |
| `work/c12-batch6-checkpoint` | `71c7ce3d446d9fac59ecb85bde74a70de559deb1` | 1 | 44 | ARCHIVE_REVIEW |
| `work/c12-batch7-checkpoint` | `c1e58cb4ece57d5d7b8b5a6d3dd453ee16f3bbc6` | 1 | 42 | ARCHIVE_REVIEW |
| `work/c12-batch8-checkpoint` | `c196d7434b62307145b65c2c405ed265eb3bab6e` | 1 | 40 | ARCHIVE_REVIEW |
| `work/c12-batch9-checkpoint` | `d48cf092c43d87c9d648e3c71e2bd321b2c1688e` | 2 | 38 | ARCHIVE_REVIEW |
| `work/c12-batch10-checkpoint` | `df9570ea5e1849d95279c5310ac92be4fd7a0002` | 1 | 37 | ARCHIVE_REVIEW |
| `work/c12-batch11-checkpoint` | `c0f3b9fcf5f06ccaca06831f0e131a3d256a21bf` | 1 | 36 | ARCHIVE_REVIEW |
| `work/c12-batch12-checkpoint` | `b95dde042906339253d831c4c04bcf623cd8050d` | 1 | 35 | ARCHIVE_REVIEW |
| `work/c12-batch12-ir10` | `44187479ec8f2c7c4f22f17ad869387637ae3139` | 3 | 35 | HOLD_SPECIAL |
| `work/c12-batch13-checkpoint` | `c2e0a6992f21dec15fc92fd68954e1911464627a` | 1 | 34 | ARCHIVE_REVIEW |
| `work/c12-batch14-checkpoint` | `10160c00ea4c8e80db96bc686e112f57e3048732` | 2 | 30 | ARCHIVE_REVIEW |
| `work/c12-batch15-checkpoint` | `d1ced9d27c6bd846bef21bbf5e79cbe755129843` | 2 | 28 | ARCHIVE_REVIEW |
| `work/c12-batch16-checkpoint` | `c89e76401b267a6ccf4c784b6d07ccee35895ea7` | 2 | 26 | ARCHIVE_REVIEW |
| `work/c12-batch17-checkpoint` | `236c3fa76ae4faad06d9bd62a303f989f8d4f0a9` | 2 | 24 | ARCHIVE_REVIEW |
| `work/c12-batch18-checkpoint` | `18a5a33df41646a5d38e1ca3f131fd0c05d56b95` | 2 | 22 | ARCHIVE_REVIEW |
| `work/c12-batch19-checkpoint` | `206948c4aab2b61a42c2a5a3930b41af83b52f48` | 4 | 20 | ARCHIVE_REVIEW |
| `work/c12-batch20-checkpoint` | `d7a1e8afc1b8a7662269f8376259e8005d62ce86` | 2 | 19 | ARCHIVE_REVIEW |
| `work/c12-batch21-checkpoint` | `0d4e30960a5fed815246d9aacb5d72c6358cd6a7` | 1 | 17 | ARCHIVE_REVIEW |
| `work/c12-batch22-checkpoint` | `12cf495eac06186d053665bd3302e704da2c6255` | 1 | 16 | ARCHIVE_REVIEW |
| `work/c12-batch23-checkpoint` | `981a092ef01920756610dcea10fae84f6d410bd6` | 1 | 15 | ARCHIVE_REVIEW |
| `work/c12-batch24-checkpoint` | `e07ee8c35cdadb51c1be0e9661775e1a2ac41f7e` | 1 | 14 | ARCHIVE_REVIEW |
| `work/c12-batch25-checkpoint` | `dccc5e2630328f383910f4cbb6290eea428d372f` | 1 | 13 | ARCHIVE_REVIEW |
| `work/c12-batch26-checkpoint` | `bd339d66543dbbb2ade4e4eb38b6506f11f79001` | 1 | 12 | ARCHIVE_REVIEW |
| `work/c12-ir17-checkpoint` | `1434e8f2dc6f935401f17fb8f915a21220c298a8` | 1 | 33 | HOLD_SPECIAL |
| `work/c12-ir20-explanation` | `4d9663d35dbea9e5cb0b6e342939de6d9e961af7` | 1 | 19 | HOLD_SPECIAL |
| `work/c12-ir26-release` | `fc97acf1e64073a37bec7075542a5458043720b7` | 2 | 18 | HOLD_SPECIAL |
| `work/c12-reading-plan` | `b21e9628e9500f6e17c68537856b7d82631d5136` | 9 | 52 | HOLD_SPECIAL |
| `work/context-coverage` | `9635c1d569cbb48132355f0776c1e00c4d76aa72` | 165 | 9 | HOLD_SPECIAL |
| `work/id1510-verified-release` | `d970495acf2831b284f95aff390cd23a082a5ae3` | 1 | 11 | HOLD_OPEN_PR (#42) |
| `work/independent-audit-throughput` | `00173b427952e4fce319609a30584909e51d6650` | 33 | 47 | HOLD_SPECIAL |
| `work/independent-queue` | `02327e0a824933f857ffa0c036a089310028b98d` | 145 | 47 | HOLD_SPECIAL |
| `work/ir01-adjudication` | `214dd80548ec305de215792c78cb81dc06d69747` | 2 | 48 | HOLD_SPECIAL |
| `work/ir02-ir07-adjudication` | `a31671cef26d3ba8c80eb50b4eb643886b334b80` | 16 | 47 | HOLD_SPECIAL |
| `work/lexical-distractor-pilot` | `080f24591bbca5496a6737aac35298ffc8f6097d` | 4 | 33 | HOLD_SPECIAL |
| `work/v132-checkpoint` | `3a569261554202b129c4019b5a3725d76ee93b17` | 1 | 537 | ARCHIVE_REVIEW |
| `work/v135-checkpoint` | `b40fde2513858599c2ae3e2cd8e33765a6a6dd58` | 1 | 527 | ARCHIVE_REVIEW |
| `work/v136-checkpoint` | `f3c84aa22421e7cac00441e5e71159adb066a1bd` | 1 | 524 | ARCHIVE_REVIEW |
| `work/v137-checkpoint` | `3953f63b4dae393b7ac1fb7ce7f375d5717a4664` | 1 | 521 | ARCHIVE_REVIEW |
| `work/v139-checkpoint` | `9d42ed8f1351b49e935425ecab24b10e9414c839` | 1 | 517 | ARCHIVE_REVIEW |
| `work/v140-checkpoint` | `a5d80490c53f8c026a76b842d5b5df9e2e010220` | 1 | 515 | ARCHIVE_REVIEW |
| `work/v141-checkpoint` | `5dc0023a8878ce6f90465af078222bc435c4cb79` | 1 | 513 | ARCHIVE_REVIEW |
| `work/v142-checkpoint` | `83352684266b85a43f010fe239acf9895e9b88fd` | 1 | 510 | ARCHIVE_REVIEW |
| `work/v143-checkpoint` | `2a809bd3bb400f47c2aacc319a79ba67ace3b84c` | 1 | 507 | ARCHIVE_REVIEW |
| `work/v144-checkpoint` | `3c917db8d98b6898c5c77948a676a9f82aad03e2` | 1 | 505 | ARCHIVE_REVIEW |
| `work/v145-checkpoint` | `cee84426e91160a1e6b63fa5380624a6169b83d1` | 1 | 503 | ARCHIVE_REVIEW |
| `work/v146-checkpoint` | `e36b194ae690f35637e23015a480cb1265bcb5c5` | 1 | 499 | ARCHIVE_REVIEW |
| `work/v147-checkpoint` | `9e6bf533ff25b5830d48c7691f98e9d1da058f63` | 1 | 497 | ARCHIVE_REVIEW |
| `work/v148-checkpoint` | `0b350ff49f575995d2b3fd7e864201c919c6b618` | 1 | 495 | ARCHIVE_REVIEW |
| `work/v149-checkpoint` | `26b1f64925cd0553a6732d8819c3573e18304b98` | 1 | 493 | ARCHIVE_REVIEW |
| `work/v150-checkpoint` | `d57310d778d6450248901c140e626e9f7c88695b` | 1 | 491 | ARCHIVE_REVIEW |
| `work/v151-checkpoint` | `6d7bb805dd73e34d3a7a1e50496d8ea7525ed858` | 1 | 489 | ARCHIVE_REVIEW |
| `work/v152-checkpoint` | `f960a8981b710d54d05c93b8b71e46d21f18530e` | 1 | 487 | ARCHIVE_REVIEW |
| `work/v154-checkpoint` | `da1418b47d95785955db602023e99561d26153f8` | 6 | 464 | ARCHIVE_REVIEW |
| `work/v155-checkpoint` | `dcb2d5ad279d8cdd283a91f09cb553169319a9cb` | 2 | 452 | ARCHIVE_REVIEW |
| `work/v156-checkpoint` | `147c6981d67bb3302ad208352ba3afaa1721a391` | 2 | 445 | ARCHIVE_REVIEW |
| `work/v157-checkpoint` | `6341e163ebe625dc7f0a416e0d12b461d69d77d0` | 1 | 439 | ARCHIVE_REVIEW |
| `work/v158-checkpoint` | `19aeecf821d4a28bb3b0264ad9634007d0926c8c` | 1 | 433 | ARCHIVE_REVIEW |
| `work/v159-checkpoint` | `c16d70efe62f3baaab988af8bd34329939b363b0` | 2 | 427 | ARCHIVE_REVIEW |
| `work/v160-checkpoint` | `4cdc0b88dd775e9a098fdeb3ccf35dc650897239` | 1 | 420 | ARCHIVE_REVIEW |
| `work/v161-checkpoint` | `4a2e7e033a9977b564b0e5505e3b5583771e4430` | 1 | 414 | ARCHIVE_REVIEW |
| `work/v162-checkpoint` | `98e6d3f9f17ba9ecdce77dcdc88ac20f2af10edd` | 1 | 408 | ARCHIVE_REVIEW |
| `work/v163-checkpoint` | `91f4e1706863965defc10c895243ed7b02899b7d` | 1 | 394 | ARCHIVE_REVIEW |
| `work/v164-checkpoint` | `252ce2ffc61910af26e440b6393ce17d23bb8a37` | 1 | 389 | ARCHIVE_REVIEW |
| `work/v165-checkpoint` | `6a3a26a9df62d0966c2c5bdaeb1689eb06734919` | 1 | 381 | ARCHIVE_REVIEW |
| `work/v166-checkpoint` | `c2ca6179b5e3a219a7ba740aa0ac9df9d9b9cdde` | 1 | 374 | ARCHIVE_REVIEW |
| `work/v167-checkpoint` | `516bbd5521a841ad89546e02fb980f80c6b0a0d9` | 1 | 368 | ARCHIVE_REVIEW |
| `work/v168-checkpoint` | `7d8fe64f94bc1ac4870f62736c6a9bb6f3be0d03` | 2 | 364 | ARCHIVE_REVIEW |
| `work/v169-checkpoint` | `bcbf7535895decec07d7b3bdbd362217deb4a4c3` | 1 | 357 | ARCHIVE_REVIEW |
| `work/v170-checkpoint` | `ef1c7b0fd342a6a0fe6f2cc26e4e9b119a403e31` | 1 | 353 | ARCHIVE_REVIEW |
| `work/v171-grammar-order-checkpoint` | `759544ddfa632ff19da385cc23f3bc21b11271b1` | 41 | 321 | HOLD_OPEN_PR (#2) |
| `work/v172-c10-followups` | `c489004c17c2f5917aec6d332bd255b63b4b6f88` | 31 | 305 | HOLD_OPEN_PR (#3) |
| `work/v173-c10-3761-3764` | `14de8eb83449f178ecc5a47790fc0f8d571dd739` | 22 | 304 | HOLD_OPEN_PR (#4) |
| `work/v174-c10-remaining-open-ids` | `1f9a027c2cb4bcbafed9d00bffce74ae863fd0f7` | 20 | 302 | HOLD_OPEN_PR (#5) |
| `work/v175-c10-remaining-open-ids` | `57c0ee3788ce7bea84bc22a85386dae04eeb044d` | 12 | 301 | HOLD_OPEN_PR (#7) |
| `work/v176-c10-remaining-open-ids` | `676c3df540ab8ca616ebf120d14dc4110ac40827` | 9 | 297 | ARCHIVE_REVIEW |
| `work/v177-c10-pos-followups` | `de05f7c6d290f87de806896cc3646f104fc4f3bc` | 13 | 296 | ARCHIVE_REVIEW |
| `work/v178-c10-next-pending` | `de4e519612287d3efd28c88b483349f412f7222f` | 19 | 292 | ARCHIVE_REVIEW |
| `work/v179-c11-context-quiz-review` | `d55542503d39373084b8f9a6ec4fb361a9d27545` | 7 | 281 | HOLD_OPEN_PR (#8) |
| `work/v179-c11-reading-diagnostics` | `c88d60dffd669278094165ace76d71efe41f9a20` | 1 | 281 | ARCHIVE_REVIEW |
| `work/v180-c11-cloze-diagnostics` | `4cc1bfa6dca558768f3dd95187969d9958144814` | 7 | 279 | ARCHIVE_REVIEW |
| `work/v181-c11-id2433-quiz-review` | `12d4fea4cdbb85d550ee40bef42137736aac2fc1` | 49 | 279 | ARCHIVE_REVIEW |
| `work/v182-c11-reading-pool-review` | `802ff341cc5a4fae7e936a52f739ada2c08b7c93` | 20 | 278 | ARCHIVE_REVIEW |
| `work/v183-c10-pending-454-483` | `e3fe736b878c95969df8f19b3cf9b28bdfcedf0c` | 3 | 275 | ARCHIVE_REVIEW |
| `work/v186-c10-next-pending` | `3f9264d9ff89ccd7cb8ff8ce7b58568448ecb2c6` | 36 | 257 | ARCHIVE_REVIEW |
| `work/v187-c10-next-pending` | `2bd0e80439a1f9606f7821a72f2894db5bd55667` | 29 | 254 | ARCHIVE_REVIEW |
| `work/v188-c10-next-pending` | `a6e997ba06b52b63421591625fe675a0d02dcef4` | 31 | 252 | ARCHIVE_REVIEW |
| `work/v189-c10-next-pending` | `73c39db025a639d66be8b17e0fdc29c1e8c2819c` | 21 | 249 | ARCHIVE_REVIEW |
| `work/v190-c10-next-pending` | `fc22e9633d4542c5a61b845ad114c4ef6ead13a5` | 31 | 247 | ARCHIVE_REVIEW |
| `work/v191-c10-next-pending` | `4315d84c7e5e1aeca01092f6919e73f0c3b7e5e0` | 23 | 242 | ARCHIVE_REVIEW |
| `work/v192-c10-next-pending` | `f24f43ad3a9b0eacad386b8652401f4825dd5aff` | 24 | 240 | ARCHIVE_REVIEW |
| `work/v193-c10-next-pending` | `d2b41dd83b4a6a71edc56318d053190faafa14c5` | 22 | 237 | ARCHIVE_REVIEW |
| `work/v194-c10-next-pending` | `40f712ab0e816c57b5fb7a8cfae4bf770eb83a8b` | 20 | 235 | ARCHIVE_REVIEW |
| `work/v195-c10-next-pending` | `03815e27c5d685215333eb9d65139e65ec234491` | 22 | 233 | ARCHIVE_REVIEW |
| `work/v196-c10-next-pending` | `59304ae337e8d34bb9294c17d3f8e64df4feea2e` | 23 | 231 | ARCHIVE_REVIEW |
| `work/v197-c10-next-pending` | `4061cbe253e1d7080cd1ce7c669934d669b6308c` | 20 | 229 | ARCHIVE_REVIEW |
| `work/v198-c10-next-pending` | `1f80ed710fab1178cec695e0fd18c40f059f6feb` | 43 | 227 | ARCHIVE_REVIEW |
| `work/v199-c10-next-pending` | `aef6be4961d2c597353cf2081fedefd71cee17be` | 24 | 223 | ARCHIVE_REVIEW |
| `work/v200-c10-next-pending` | `67409b33e36a31503aa6d1f4aa9cb7e0aa0a209d` | 28 | 219 | ARCHIVE_REVIEW |
| `work/v201-c10-next-pending` | `bcf612ce57e58b2dc548d0eccdd779a2153aab4b` | 23 | 214 | ARCHIVE_REVIEW |
| `work/v202-c10-next-pending` | `7ca1d0c5a95e129fc91348059865acaa01fab911` | 40 | 210 | ARCHIVE_REVIEW |
| `work/v203-c10-next-pending` | `3729c65f6b55557f097fb627d9b6f3ac335c8243` | 29 | 200 | ARCHIVE_REVIEW |
| `work/v204-c10-next-pending` | `c9f49768bac9968ebb0e05c64932e71fc6b96dc5` | 22 | 192 | ARCHIVE_REVIEW |
| `work/v205-c10-next-pending` | `3d87b578a5047d8396c57b4bd00f5c78ad88f140` | 21 | 184 | ARCHIVE_REVIEW |
| `work/v206-c10-next-pending` | `f05a54cf9259fc461df79958d21ddbab3883f297` | 19 | 178 | ARCHIVE_REVIEW |
| `work/v207-c10-next-pending` | `8b40026d8bc685ba48752d68ee3bb3d3772d2180` | 33 | 172 | ARCHIVE_REVIEW |
| `work/v208-c10-next-pending` | `78eedacad92d7215dfe77e03e9438e3f4d2ebea7` | 21 | 165 | ARCHIVE_REVIEW |
| `work/v209-c10-next-pending` | `db6b2ca798eda66ad72d6644e07bf8377da5cf8d` | 24 | 159 | ARCHIVE_REVIEW |
| `work/v210-c10-next-pending` | `d14b0412b94526e92e3b527557255c2b4b67dc5b` | 20 | 153 | ARCHIVE_REVIEW |
| `work/v211-c10-next-pending` | `23fbb9a968eb47a4bdf4025cbeac4a8234ed9fc2` | 19 | 147 | ARCHIVE_REVIEW |
| `work/v212-c10-next-pending` | `bf398fc5b7c42e710021302ce3f9e0e1196987c7` | 35 | 141 | ARCHIVE_REVIEW |
| `work/v213-c10-next-pending` | `87aed1b933cad73e27b0f78894f9c89bc45bc883` | 39 | 133 | ARCHIVE_REVIEW |
| `work/v214-c10-next-pending` | `4db8d32677e521971512de1bf3d43997fb4d89a4` | 30 | 127 | ARCHIVE_REVIEW |
| `work/v215-c10-next-pending` | `a59c753e73d25c5d507c1aa6e83a1841d178b453` | 33 | 113 | ARCHIVE_REVIEW |
| `work/v216-c10-next-pending` | `7ca5bc8f8185b63bf5f8daa14617f9b7c35b10c4` | 4 | 108 | ARCHIVE_REVIEW |
| `work/v217-c10-next-pending` | `2caa64d4dcfd60dff899a145a2823e28a1a3e3d8` | 3 | 107 | ARCHIVE_REVIEW |
| `work/v218-c10-next-pending` | `fae32e16cdad7497b2824f27284d0ada6f1d573e` | 12 | 106 | ARCHIVE_REVIEW |
| `work/v219-c10-next-pending` | `1c5dca027fdb8f0a8de9ea280fb374d1b8e1c89c` | 8 | 105 | ARCHIVE_REVIEW |
| `work/v220-c10-next-pending` | `1e719528d667548e6bbdf18554f16adacec714ba` | 5 | 102 | ARCHIVE_REVIEW |
| `work/v221-c10-next-pending` | `5916daf813b8df2e6440bfb064d9d015ddfe421d` | 6 | 99 | ARCHIVE_REVIEW |
| `work/v222-c10-next-pending` | `b524a13b9875a405a48173bdff7e012e6a04485a` | 4 | 94 | ARCHIVE_REVIEW |
| `work/v223-c10-next-pending` | `9edebfe32726e41f56d72a3df1466a3cdcefc813` | 4 | 91 | ARCHIVE_REVIEW |
| `work/v224-c10-next-pending` | `4f6c049e229b696ab23fd78c144140832440deca` | 10 | 86 | ARCHIVE_REVIEW |
| `work/v225-c10-next-pending` | `65fd3ee49f7c0b75a852c9e437d2bd28cd01d9ad` | 8 | 82 | ARCHIVE_REVIEW |
| `work/v226-c10-next-pending` | `8650acd3a3c5ec93dc6648da24416e6a83578050` | 4 | 79 | ARCHIVE_REVIEW |
| `work/v227-c10-old-followups` | `2d97f473c37631bb271a90621f17486682f91315` | 5 | 75 | ARCHIVE_REVIEW |
| `work/v228-c10-next-pending` | `0d594bb556dafe3426a41e4577622ac2a12fc7cb` | 2 | 72 | ARCHIVE_REVIEW |
| `work/v229-c11-pos-map` | `86e747ab0ac69497705c7d9a73f5a7ec42d1860a` | 62 | 69 | HOLD_SPECIAL |
| `work/v230-c11-next-blockers` | `1d5b87c916c915cbf73185fe543491e8c40d9484` | 42 | 60 | HOLD_OPEN_PR (#41) |
| `work/v230-pos-isolation` | `ec3e476967a6445e0e4f31e04ba04e11836fa192` | 51 | 60 | HOLD_SPECIAL |
| `work/v230-reviewed-cloze-gate` | `2bd01e0406f6be24912a2753ed298cb5128dc040` | 48 | 60 | HOLD_SPECIAL |
| `work/v231-c11-last-blockers` | `1fdc600ad4cde3fbf9e7171e6ccc1101e862cc4e` | 44 | 60 | HOLD_SPECIAL |
| `work/vocab-audit-pilot` | `cbae2e232b74c4e35205589853d6685ccb527acb` | 13 | 485 | HOLD_OPEN_PR (#1) |
