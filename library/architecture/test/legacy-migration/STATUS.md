# wp-legacy-migration — review record

## Исправление #371 — извлечение решений в draft вместо архива

Владелец уточнил цель 2026-12-07: удалить старые описания архитектуры из прежних каталогов `library` после переноса всех полезных идей в новый подход. Для ещё не реализованных VP сейчас сохраняем содержательные наработки в `library/architecture/draft/`, не реализуем VP. Сырые снимки старых скилов и массовые пометки `retired` не выполняют этот перенос.

Ветка/рабочее дерево `wp-legacy-migration-cache-retirement-review` от head #371 `3e3d66f0e583a99b53b9ed92ea06a4e8f939214c`; исправление отдельным PR в `wp-legacy-migration-cache-retirement`. #371 остаётся draft до принятия исправления. Новый пользовательский смысл заменяет архивный вариант ниже; прежние записи сохраняют историю, а не утверждают выполнение текущей цели.

| Артефакты | Действие | Проверяемый результат |
|---|---|---|
| `library/architecture/draft/README.md` и `draft/service/cache/{README,storage,data}.md` | Новые самостоятельные материалы на русском | Полезные требования Go/.NET, поведение, примеры, ограничения, открытые вопросы и получатели; без старой структуры Solution/Plateau, скиллов и фиктивной готовности |
| `docs/service/reference/cache/` | Удаление прежних 16 снимков и архивных документов | В новой архитектуре не остаётся копии старого подхода под расширением `.txt` |
| Старые Go-потребители из карты переноса | Снять массовые предупреждения, удалить ложные зависимости и исправить ссылки | Текущие зависимости не указывают на удалённый скилл; история привязана к исходному коммиту; смешанные обязанности не объявлены перенесёнными |
| `test/legacy-migration/transfers/cache.json` и `check_cache_retirement.py` | Переработка происхождения и проверки | Каждый исходный материал связан с извлечённой идеей/обоснованным отказом; восемь файлов самостоятельного скилла удалены, а не только переименованы |
| `audit.py`, его тесты и JSON-снимки | Обновление источника стабильных ID | Минимальная карта исполнения вместо зависимости от сырого архива; история адресов не является активными описаниями |
| Anchor, backlog, cache-разбор и журнал | Обновление цели и фактического результата | Перенос полезного → удаление обработанного; весь старый Go-каталог ещё не объявляется удалённым |

Не меняем текущие реализации/готовность VP и не переписываем старые приложения. Граница удаления дополнительных cache-only описаний проверяется отдельно от смешанных файлов; полное удаление старых каталогов остаётся конечным результатом WP, а не заменяется архивом. До commit: проверка содержания/traceability, ссылок, инвентаризации, импорта, механических gates и независимый аудит. Бюджет исправления — до 150 путей.


### Результат исправления и проверки — 2026-12-07

- D29 (уточнение владельца): цель — перенести полезные идеи в новый подход и удалить старые описания; для недоставленных VP достаточно содержательных draft, без реализации сейчас. Архив старой структуры не является результатом переноса.
- D30: полезное из 26 материалов Go/.NET связано с S1–S8/D1–D7; удалены 8 файлов самостоятельного решения и 9 чисто cache-описаний. Прежние 16 сырых снимков удалены. Карта переноса содержит только происхождение, получателей и состояния потребителей.
- D31: массовые `retired`-пометки сняты; зависимости и inventories исправлены по фактическим удалениям. Draft не выдаётся за применённый solution, адаптер, ADR или реализацию. Оставшиеся смешанные инструкции перечислены как незавершённый остаток, их алгоритмы/runtime не переписаны.
- Проверки прошли: смысл/покрытие извлечения, 17 удалений, 52 исходных файла-потребителя / 255 записей ссылок, отсутствие сырого архива и старых ссылок; все ссылки draft и получателей; инвентаризация 3242 файлов / 670 скилов / 17358 ссылок; 11 регрессий, backlog/model, направление ссылок, прежняя Go-проверка и diff.
- Полный `bash test/test.sh` после штатной установки Mermaid-зависимостей прошёл; импорт 807 скилов в две цели. Десять удалённых skill identities в целях отсутствуют. Ни текущая реализация VP, ни код старых примеров не изменены; runtime-реализации новых VP не выполнялись.
- Независимая проверка исправила уточнение Critical/NonCritical TaskBox, устаревшие архивные формулировки, ложные роли draft и 12 текстовых указателей на удалённые descriptions. Финальный проход подтвердил полноту источников, ссылки, импорт, snapshots/ID/round-trip и отсутствие оставшихся замечаний.

Фактический бюджет: 86 путей исправления относительно #371 и 73 совокупных пути относительно принятого package-head, считая перенос как удаление плюс добавление. Оба меньше 150. #371 остаётся draft, пока исправление не принято; [PR #372](https://github.com/InsonusK/ai-skills/pull/372) опубликован в ветку #371. Проверка публикации подтвердила все 86 файловых patches без пропусков и усечения; additions/deletions совпадают. Сначала принять #372, затем проверять исправленный совокупный #371. Временные локальные скрипты и журналы убраны после сохранения результатов. Конечная цель полного удаления старых подходов остаётся открытой до обработки остальных групп.

## История отклонённого архивного варианта #371

Владелец принял #370 и попросил выполнять уже разобранные группы до новых обзоров. Исходный коммит `7e8fcbc34eefe7f9bd4148b00e22936ad9a754e6`; рабочее дерево/ветка `wp-legacy-migration-cache-retirement`, PR в `wp-legacy-migration`. Разбор версий записей принят; его отдельная реализация или удаление источников ещё не выполнены.

Первая группа исполнения — принятое кеширование (#361/#362). Перенос в справочник не объявляет готовый cache-VP: варианты и текущая готовность остаются прежними. Новые текущие правила не создаются; правки старых скилов ограничены исправлением ссылок и обозначением выведенного cache-вклада, без модернизации их алгоритмов/формата. Для размещения/ссылок применены `library-layout` и `skill-design` с `skill-content`/`skill-tags`.

| Группа файлов | Действие | Причина |
|---|---|---|
| Восемь файлов `solution-cached-db.skill` | Перенос без изменения байтов в `docs/service/reference/cache/go/solution/`, расширение `.txt` | Сохранить исходные требования/ADR/шаблоны без регистрации прежнего скилла |
| Восемь cache-фрагментов представительного Go-примера | Копии `.txt` в `docs/service/reference/cache/go/example/` | Сохранить поведение и границы прежних тестов; это не отдельный запускаемый проект |
| Точные потребители прежнего имени/пути, перечисленные ниже | Исправить ссылки; cache-инструкции зависимых шаблонов пометить как исторические | Не оставить обязательную ссылку на удалённый скилл; прочие обязанности этих источников ещё не разобраны |
| `docs/service/reference/cache/README.md`, `manifest.json` | Новые постоянные справочник и карта происхождения/хешей | Точки входа для двух будущих cache-задач, полная судьба исходных файлов и потребителей |
| `test/legacy-migration/check_cache_retirement.py` | Новая механическая проверка | Проверить сохранность 16 файлов, удаление восьми прежних путей, отсутствие живых ссылок и неизменность примеров |
| Принятый cache-разбор, anchor, журнал, очередь, retirement и две cache-карточки | Обновление результата и ссылок | Отделить выполненный перенос источника от будущей разработки cache-VP |
| Снимки инвентаризации | Перегенерация штатным `audit.py --write` | Учесть удалённый скилл, смену ссылок и хешей; не менять политики остальных источников |

Дополнение к проверкам: `audit.py` распознаёт постоянные снимки кеширования как историю, включая прежний ADR; `test_audit.py` проверяет это, чтобы снимок не выдавался за действующее решение. Старый Go `agent/check.sh` перестаёт ожидать уже выведенный `cached-db`. Эти три файла входят в тот же бюджет.

Точные исходники и получатели архива:

- `library/go/architecture/solutions/solution-cached-db.skill/Implementation/cmd/{service}/main.go.extend.md` → `library/architecture/docs/service/reference/cache/go/solution/Implementation/cmd/{service}/main.go.extend.md.txt` (move).
- `library/go/architecture/solutions/solution-cached-db.skill/Implementation/internal/config/config.go.extend.md` → `library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/config/config.go.extend.md.txt` (move).
- `library/go/architecture/solutions/solution-cached-db.skill/Implementation/internal/domain/interfaces/{cache-port}.go.create.md` → `library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/domain/interfaces/{cache-port}.go.create.md.txt` (move).
- `library/go/architecture/solutions/solution-cached-db.skill/Implementation/internal/domain/services/{service}.go.extend.md` → `library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/domain/services/{service}.go.extend.md.txt` (move).
- `library/go/architecture/solutions/solution-cached-db.skill/Implementation/internal/infrastructure/{cache}/Package.create.md` → `library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/infrastructure/{cache}/Package.create.md.txt` (move).
- `library/go/architecture/solutions/solution-cached-db.skill/Implementation/internal/infrastructure/{cache}/store.go.create.md` → `library/architecture/docs/service/reference/cache/go/solution/Implementation/internal/infrastructure/{cache}/store.go.create.md.txt` (move).
- `library/go/architecture/solutions/solution-cached-db.skill/adr/business-named-port-not-generic-cache.md` → `library/architecture/docs/service/reference/cache/go/solution/adr/business-named-port-not-generic-cache.md.txt` (move).
- `library/go/architecture/solutions/solution-cached-db.skill/solution-cached-db.skill.md` → `library/architecture/docs/service/reference/cache/go/solution/solution-cached-db.skill.md.txt` (move).
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/interfaces/reputation_cache.go` → `library/architecture/docs/service/reference/cache/go/example/internal/domain/interfaces/reputation_cache.go.txt` (copy-reference).
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/interfaces/reputation.go` → `library/architecture/docs/service/reference/cache/go/example/internal/domain/interfaces/reputation.go.txt` (copy-reference).
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/linkcheck.go` → `library/architecture/docs/service/reference/cache/go/example/internal/domain/services/linkcheck.go.txt` (copy-reference).
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/infrastructure/reputationcache/store.go` → `library/architecture/docs/service/reference/cache/go/example/internal/infrastructure/reputationcache/store.go.txt` (copy-reference).
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/features/check.feature` → `library/architecture/docs/service/reference/cache/go/example/internal/domain/services/features/check.feature.txt` (copy-reference).
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/test/check_steps_test.go` → `library/architecture/docs/service/reference/cache/go/example/internal/domain/services/test/check_steps_test.go.txt` (copy-reference).
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/test/world_test.go` → `library/architecture/docs/service/reference/cache/go/example/internal/domain/services/test/world_test.go.txt` (copy-reference).
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/examples/internal/domain/services/test/runner_test.go` → `library/architecture/docs/service/reference/cache/go/example/internal/domain/services/test/runner_test.go.txt` (copy-reference).

Точный список потребителей для исправления/пояснения:

- `library/go/architecture/agent/DECISIONS.md`.
- `library/go/architecture/agent/INVARIANTS.md`.
- `library/go/architecture/plateau/gw009-001/structure/plateau-gw009-001--file-cmd-service-main.skill.md`.
- `library/go/architecture/plateau/gw009-001/structure/plateau-gw009-001--file-config-config.skill.md`.
- `library/go/architecture/plateau/gw009-001/structure/plateau-gw009-001--file-domain-interfaces-reputation-cache.skill.md`.
- `library/go/architecture/plateau/gw009-001/structure/plateau-gw009-001--file-domain-services-linkcheck.skill.md`.
- `library/go/architecture/plateau/gw009-001/structure/plateau-gw009-001--file-infrastructure-reputationcache-store.skill.md`.
- `library/go/architecture/plateau/gw009-001/structure/plateau-gw009-001--package-domain-interfaces.skill.md`.
- `library/go/architecture/plateau/gw009-001/structure/plateau-gw009-001--package-infrastructure-reputationcache.skill.md`.
- `library/go/architecture/plateau/gw009-001/structure/plateau-gw009-001--repo-gw009-001.skill.md`.
- `library/go/architecture/plateau/plateau-cached-service/plateau-cached-service.skill/plateau-cached-service.skill.md`.
- `library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-cmd-service-main.skill.md`.
- `library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-config-config.skill.md`.
- `library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-domain-interfaces-reputation-cache.skill.md`.
- `library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-domain-services-linkcheck.skill.md`.
- `library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--file-infrastructure-reputationcache-store.skill.md`.
- `library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-domain-interfaces.skill.md`.
- `library/go/architecture/plateau/plateau-cached-service/structure/plateau-cached-service--package-infrastructure-reputationcache.skill.md`.
- `library/go/architecture/plateau/plateau-integrated-service/plateau-integrated-service.skill/plateau-integrated-service.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/plateau-persistent-service.skill/plateau-persistent-service.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-cmd-service-main.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-config-config.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-domain-interfaces-reputation-cache.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-domain-services-linkcheck.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--file-infrastructure-reputationcache-store.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--package-domain-interfaces.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--package-infrastructure-reputationcache.skill.md`.
- `library/go/architecture/plateau/plateau-persistent-service/structure/plateau-persistent-service--repo-persistent-service.skill.md`.
- `library/go/architecture/plateau/plateau-repository.md`.
- `library/go/architecture/registry/cmd-service-main-go.md`.
- `library/go/architecture/registry/internal-config-config-go.md`.
- `library/go/architecture/registry/internal-domain-services-service-go.md`.
- `library/go/architecture/registry/repo-root.md`.
- `library/go/architecture/solutions/solution-go-domain-logic.skill/solution-go-domain-logic.skill.md`.
- `library/go/architecture/solutions/solution-go-domain-ports.skill/adr/shared-prerequisite-not-common-baseline.md`.
- `library/go/architecture/solutions/solution-go-domain-ports.skill/solution-go-domain-ports.skill.md`.
- `library/go/architecture/solutions/solution-go-kafka-producer.skill/solution-go-kafka-producer.skill.md`.
- `library/go/architecture/solutions/solution-persistent-db.skill/Implementation/internal/domain/interfaces/{store-port}.go.create.md`.
- `library/go/architecture/solutions/solution-persistent-db.skill/Implementation/internal/domain/services/{service}.go.extend.md`.
- `library/go/architecture/solutions/solution-persistent-db.skill/Implementation/internal/infrastructure/{store}/Package.create.md`.
- `library/go/architecture/solutions/solution-persistent-db.skill/adr/postgres-via-pgx.md`.
- `library/go/architecture/solutions/solution-persistent-db.skill/solution-persistent-db.skill.md`.
- `library/go/architecture/variability-map.md`.

Ссылки через каталог-предок и общие selections отдельно фиксируются в manifest: они не требуют замены на выдуманный cache-VP. История не переписывает прежние решения как нынешние. Полный бюджет: 8 удалений + 16 файлов справочника + перечисленные потребители + 11 документов/проверок + штатные JSON-снимки, меньше 150 путей; фактический diff проверяется перед PR.

Проверки: хеши и охват архива; ссылки/потребители; свежесть снимков и регрессии аудитора; backlog/model/link-direction; `aism sync` с проверкой отсутствия прежней идентичности; прежние 11 Go-сценариев на заглушках (не тест Redis); отдельное независимое чтение. Остальные части plateau/решений и старые .NET/Python источники не удаляются этой группой.

### Решения исполнения кеширования

- D25 (поручение владельца): сначала выполнять уже принятые cache/logging/concurrency-группы, затем продолжать новые обзоры; не дожидаться разбора всего каталога.
- D26: `solution-cached-db` выведен как самостоятельный скилл, 8 исходников и 8 фрагментов примера сохранены побайтно в постоянном справочнике. Текстовый снимок `.txt` не регистрирует скилл; это проверено импортом.
- D27: 43 прямых потребителя получают исправленные ссылки и явный исторический статус cache-вклада; Go-проверка больше не ожидает выведенный скилл. История сохраняет прежние решения. Связи `created_by` не выдают архивный файл за действующий скилл.
- D28: оставшиеся составные plateau/копии кода и другие обязанности частично затронутых решений пока не удалены; их отдельный разбор ещё нужен. Две существующие cache-задачи владеют полезными требованиями, .NET-планом и Go-исходниками. Новый VP/выпуск не выбран, готовность не изменена.

### Упаковка инвентаризации

Вывод одного источника не перенумеровывает чужие стеки: manifest справочника сохраняет прежние path/owner-слоты, новые справочные потребители добавляются в конец таблицы путей. Исторический path-слот не является активным исходником или действующим ADR. Новый regression проверяет стабильность после удаления owner, scoped checker сравнивает реальные baseline IDs; round-trip отдельно проверяет действующие files/units. Это исправление механики доказательств, текущая архитектура не меняется. Независимый дополнительный проход подтвердил все прежние path ID, оставшиеся owner ID, точное декодирование действующих файлов/владельцев/политик/потребителей, fingerprint и отсутствие выведенного скилла среди активных записей; 11 регрессий и scoped checker прошли.

### Проверки исполнения кеширования — 2026-12-06

- Проверены 16 хешей и происхождение в исходном коммите, удаление 8 прежних путей, точный набор 52 файлов-потребителей и 255 исходных ссылок. Состав потребителей сверяется с принятым baseline-снимком, а собственные ссылки восстанавливаются из архивных исходников.
- Инвентарь обновлён штатно: 3251 оставшийся файл, 679 скилов, 17580 локальных ссылок. Справочник проверяется отдельно и не объявляется новой архитектурной реализацией; его ADR/снимки классифицируются как история. Все 11 регрессий аудитора прошли.
- Backlog, модель, направление ссылок, прежняя Go-проверка и `git diff --check` прошли. Текущие реализации/готовность VP, приложения и старые .NET/Python/Angular/Ansible источники не меняются.
- Пример кеширования: `go test -count=1 -mod=readonly ./internal/domain/services/test` прошёл; это прежние 11 сценариев на успешных заглушках, не Redis round-trip и не проверка политики отказа/TTL.
- После locked Mermaid setup полный `bash test/test.sh` прошёл, включая импорт 816 скилов в две цели. Дополнительно инструментом создан управляемый старый скилл в обеих тестовых целях; штатный sync удалил его как orphan, оставив 816 в каждой. Снимки `.txt` не зарегистрированы как скиллы.
- Независимая проверка выявила предупреждение внутри YAML в 9 документах, недостаточную сверку списка потребителей в новом checker и устаревшую фразу в cache-разборе. Все три причины исправлены. Завершающий независимый проход подтвердил происхождение материалов, точный набор потребителей и отказ checker при подмене файла; повторно прошли ссылки, свежесть, 11 регрессий, импорт, Go-сценарии и diff. Оставшихся замечаний нет.

Фактический объём после стабилизации идентификаторов — 87 путей, считая перенос как удаление плюс добавление; лимит 150 соблюдён. История и справочные копии сохранены, а не нормализованы как новые решения. [PR #371](https://github.com/InsonusK/ai-skills/pull/371) опубликован в `wp-legacy-migration`: первая проверка публикации обнаружила скрытые большие patches двух JSON-снимков. Идентификаторы стабилизированы по справочнику происхождения: все 3432 прежних path ID и 719 оставшихся owner ID совпадают с baseline. Повторная проверка GitHub прошла после push: все 79 записей файлов доступны полностью, включая 8 точных переносов; additions/deletions каждого patch совпадают, скрытых и усечённых patches нет. Временные локальные планы, пробные программы и журналы исполнения удалены после сохранения результатов; постоянный справочник и проверки остаются. WP открыт; перенос реестра событий и обработка остальных принятых источников остаются следующими группами исполнения.

## Принятый разбор — защита от одновременного изменения записей

Исходный коммит: `3f0f62525c1177208a14402534e376e89a5dfbff` в `wp-legacy-migration`, после принятия #363 и #369. Ветка и рабочее дерево: `wp-legacy-migration-concurrency-review`; целевая ветка PR — `wp-legacy-migration`.

План ограничен шестью документами (новый разбор и пять обновлений), существенно меньше предела 150 путей. Старые источники, текущие скилы и рабочий код не меняются. Три обязательные таблицы и простой русский язык задаёт [принятый шаблон](review-template.md).

| Точный путь | Действие | Назначение |
|---|---|---|
| `library/architecture/test/legacy-migration/reviews/concurrency.md` | Новый документ | Сравнить версии строк, предварительную проверку связанных записей и HTTP-заголовки в трёх стеках; сохранить полезные требования и ограничения |
| `library/architecture/test/legacy-migration/reviews/logging.md` | Обновление статуса | Записать принятие #363/#369, не выдавая согласование разбора за реализацию реестра событий |
| `library/architecture/test/legacy-migration/STATUS.md` | Обновление | План, решения, доказательства, независимое чтение и PR этого этапа |
| `library/architecture/docs/legacy-architecture.md` | Обновление | Ссылка на новый разбор и фактическое принятие логирования |
| `library/architecture/docs/service/backlog/legacy-architecture-retirement.md` | Обновление | Сделать сохранённые требования и границу последующих решений доступными из задачи |
| `library/architecture/docs/service/backlog/README.md` | Обновление | Отразить принятый разбор логирования и следующий ограниченный разбор |

Проверки перед публикацией: ссылки и охват участников сравнения, свежесть инвентаризации, согласованность backlog и модели, направление библиотечных ссылок, отсутствие изменений исходников и `git diff --check`. Доказательства поведения: существующие проверки текущих трёх реализаций на отдельном PostgreSQL; точечная проверка старого шаблона кодирования ETag. Независимое чтение проверяет смысл сравнения и его понятность. Удаление источников и реализация новых возможностей в этот этап не входят.

### Решения этого этапа

- D22 (предложено): обычные версии строк из O1 и правила изменяемости из O2 покрыты переработанным текущим контрактом; не восстанавливать предварительное чтение/поиск сервисов проверки.
- D23 (предложено): сохранить в новом разборе полезные требования нескольких клиентских версий и HTTP-условия, их примеры и ограничения; O1 пока остаётся справочным источником. Это не готовая общая функция и не согласованный новый VP.
- D24 (граница разбора): O2 и O3 рассмотрены частично; Python не имеет старого аналога. Удаление их остальных обязанностей не обосновано этим этапом.
- Дальнейший выбор: составную проверку N1 оставляет проекту; общая возможность поверх N1/N6 или HTTP-помощник требуют конкретного потребителя, ограниченного проекта решения и отдельного принятия перед реализацией/удалением единственного источника. В этом подготовительном PR такой выбор не принят.

### Проверки этого этапа

2026-12-05: текущие примеры на отдельном PostgreSQL 18 прошли: Go — три пакета; .NET — 62 + 16 + 85 тестов; Python — 46 тестов. Начальный Python-запуск выявил неподходящий параметр локального DSN (`sslmode`), повтор с адресом для asyncpg успешен, исходники не менялись. Проба точного старого кодировщика: Base64 без кавычек принимается, выданное шаблоном значение в кавычках — нет, пустая карта принимается; это проверка шаблона, не реального HTTP-сервиса. Подробные команды и ограничения — в [разборе](reviews/concurrency.md).

Механические проверки прошли: 3 старых / 7 текущих скилов, 15 строк сравнения, все ссылки; инвентаризация свежая (3259 файлов / 680 скилов / 17667 ссылок), все девять регрессий аудитора, backlog, модель, направление библиотечных ссылок и diff. Новых исходных зависимостей разбор не добавляет. Независимый проверяющий повторил ссылки всех шести документов, охват таблиц, поиск по трём каталогам, числа потребителей, свежесть инвентаризации, девять регрессий и diff. Результаты runtime сверены с журналами, повторно проверяющим не запускались. Исправлены два замечания: верхний статус принятого логирования и пример изменения TimeLog вместо создания, не входившего в старый scope. Оставшихся замечаний нет. [PR #370](https://github.com/InsonusK/ai-skills/pull/370) опубликован в `wp-legacy-migration`: все шесть файлов показаны полностью, число строк каждого patch совпадает с заявленными добавлениями/удалениями. Отдельная временная БД остановлена и удалена; пробная программа, промежуточный инвентарь и локальные журналы удалены после сохранения результатов здесь и в разборе. Владелец принял разбор через #370; исполнение выводов отдельно, WP остаётся открыт.

## Current method — architectural directions across stacks

The owner clarified the review unit on 2026-12-03: group solutions with the same architectural responsibility across **Go, Python and .NET**, rather than review each stack independently. Each bounded direction gets one comparison and its own PR, with common requirements, stack differences and an explicit source disposition for every stack. Record absence of an old counterpart; do not invent one. Narrow an oversized direction by capability/contract while preserving the cross-stack comparison. Shared authoring procedures remain separate focused review groups.

Preserve useful work for capabilities not yet implemented; retire verified unchanged/improved replacements; investigate missing requirements before deciding whether to extend a VP, add a composable VP or decline the behavior. Preserved work is reference, not a supported legacy backend. Old Solution/Plateau authoring procedures are obsolete; inspect useful checks, compare feature/VP modeling guidance, and assess other helpers' actual use. The [anchor](../../docs/legacy-architecture.md) records this method; it supersedes global 2a/2b, whole-tree retention and stack-by-stack proposals below. The package remains open, including closure step 8.

PRs #359 and #360 were closed without merging and are not prerequisites. Initial [PR #361](https://github.com/InsonusK/ai-skills/pull/361) started from accepted stage 1 at `dc2c4b3e57574b9a37a80d94fac656cb1c00df43`. Its Go-only proposal is now expanded through a review correction from its head `8ee19a99793927401fdb71e40e20193802ed8975`, branch/worktree `wp-legacy-migration-go-cache-review-review`, targeting `wp-legacy-migration-go-cache-review`. The branch name is historical; the resulting comparison covers the cache direction across all three stacks. [Review correction #362](https://github.com/InsonusK/ai-skills/pull/362) targets #361's head. The owner merged #362 at `33619a202442a3f027daf7544be6960d05850f60`, then #361 into the package at `d828e26ec725cc0c7268c2e06e4929cab6ab418a`. The published correction comparison exposes seven complete patches (eight paths counting the rename twice), with no omissions or truncation.

## Русский язык и понятность разбора — 2026-12-05

Пользователь подтвердил слияние #366 в #363: коммит `3771d9c644093ee62db88b4632aea316e219a41e`. Новая review-ветка `wp-legacy-migration-logging-review-review-russian` создана от этого коммита и направлена в `wp-legacy-migration-logging-review`. Отложенная локальная правка шаблона перенесена после закрытия предыдущего review.

| Изменяемый файл | Действие |
|---|---|
| `library/architecture/test/legacy-migration/review-template.md` | Русский шаблон и требование писать по-русски, объясняя решения и различия человеку, впервые открывшему репозиторий |
| `library/architecture/test/legacy-migration/reviews/logging.md` | Применить требование к текущему разбору: русский текст, пояснения терминов; сохранить решения, примеры, ссылки и ограничения доказательств |
| `library/architecture/docs/service/backlog/develop-guidance-migration.md` | Обновить ссылку на переведённый заголовок реестра |
| `library/architecture/test/legacy-migration/STATUS.md` | Зафиксировать принятие #366, границы правки, проверки и публикацию |

Четыре документа. Реализации, исходные скилы, статусы задач и готовность VP не меняются. D21 (требование пользователя): подготовительный разбор пишется на русском и объясняет решения, различия и выводы простыми словами без знания истории переписки или устройства репозитория. Имена скилов, код и пути сохраняют исходное написание. Уже принятый разбор кеширования в этой коррекции не переводится. Сохранение реестра O2 остаётся обязательным требованием; предлагаемое размещение в общей базе и реализациях трёх стеков не превращается в выполненную доработку.

Проверки 2026-12-05 прошли: все ссылки, включая русский заголовок; сохранены набор исходных URL, все примеры в кодовых фрагментах и JSON-результат; 4 старых / 10 текущих скилов, 13 строк сравнения и пять кодов реестра. Инвентарь свежий: 3259 файлов / 17667 ссылок; backlog, модель, направление ссылок и diff чистые. Независимое чтение подтвердило смысл, границы предложений и доказательств. Уточнения о коде события сбоя и защите тел запросов и ответов исправлены; оставшихся замечаний нет. Прежние результаты запуска кода остаются доказательствами предыдущего этапа; runtime/masking ради перевода не запускались повторно. [PR #369](https://github.com/InsonusK/ai-skills/pull/369) показывает все четыре файла целиком, без скрытых или усечённых patches.

## O2 event-registry correction — 2026-12-05

The owner merged preparation-format PR #365 into #363 at `ab248101b965b64119d2dc92324fd87d39978821`. Follow-up feedback identifies a substantive O2 requirement missed by the earlier recommendation: a named, governed event registry is not replaced by the ability to write a numeric attribute. Branch/worktree `wp-legacy-migration-logging-review-review-events` starts from that accepted head and targets `wp-legacy-migration-logging-review` as the next isolated review correction; no earlier correction is stacked unmerged.

| Exact correction path | Treatment / purpose |
|---|---|
| `library/architecture/test/legacy-migration/reviews/logging.md` | Split registry governance from event encoding/native bridging; preserve O2 names/IDs/stability and use symbolic call-site references |
| `library/architecture/docs/service/backlog/develop-guidance-migration.md` | Own explicit registry migration, separately from optional category settings/native-ID bridging |
| `library/architecture/test/legacy-migration/review-template.md` | Require managed semantic contracts to be compared separately from serialization primitives |
| `library/architecture/test/legacy-migration/STATUS.md` | Record owner acceptance of #365, revised decisions, checks and review manifest |

Scope: four documentation paths against #363's current head, within 150. Registry implementation in current skills, runtime, old source files, task status and readiness are unchanged. D19 (owner requirement): preserve the named per-application LogEvents registry, unique stable IDs, symbolic references and the no-renumber/no-reuse rule; raw event_id literals do not deliver this contract. The source defines log-event identifiers, including lifecycle/success and failure events, not public/domain error codes or error-kinds. D20 (proposed receiving owners): migrate the common registry contract into base-plateau and its Go/.NET/Python realizations; serialization consumes registry entries, with native EventId bridging a separate optional implementation choice. Preserve existing published O2 IDs for migrated events. D17's earlier equivalence recommendation is superseded on the registry point.

Checks on 2026-12-05 pass: report/template/task links; complete 4-old/10-current traceability across 13 three-column delta rows; all five original named O2 declarations preserved; unchanged audit snapshot (3259 assets / 17667 references); backlog, design/model, library-link direction and diff checks. Independent audit found no issues after checking all four documents and the O2 source registry: exact five names/IDs/ranges, no-reuse/no-renumber, registry versus encoding/native bridge, proposed cross-stack ownership, complete 14-ID traceability, links, fresh snapshot and unchanged runtime/VP scope. No new runtime tests are claimed for this documentation correction; the earlier numeric probe proves serialization only, not registry delivery. [PR #366](https://github.com/InsonusK/ai-skills/pull/366) exposes all four correction patches without omissions or truncation.

## Preparation-format review correction — 2026-12-05

Owner feedback on #363 requires the preparation document to show exact old skills and their action plans, exact overlapping current skills, and an old-decision/current-decision/delta conclusion table with examples. The correction uses branch/worktree `wp-legacy-migration-logging-review-review` from #363 head `764195e8565fcb8e2002fb62a50ac46012be2b3d`, targeting `wp-legacy-migration-logging-review`. Recommendations remain proposals until accepted; reformatting does not approve any runtime change or source deletion.

| Exact correction path | Treatment / purpose |
|---|---|
| `library/architecture/docs/legacy-architecture.md` | Require the three preparation sections and a clear per-skill action/result for every direction |
| `library/architecture/test/legacy-migration/review-template.md` | New reusable preparation template, including old/current inventories, source-backed delta/examples and decision status |
| `library/architecture/test/legacy-migration/reviews/logging.md` | Apply that format to the logging comparison, keeping its evidence and limitations |
| `library/architecture/test/legacy-migration/STATUS.md` | Record this correction, decisions, checks and review manifest |

Scope: four documentation paths against #363's head, within 150. Old sources, skill identities, runtime/VP contracts, backlog states and readiness remain unchanged. The accepted cache report is not retroactively changed in this correction. Source/consumer inventory must remain fresh. D18 (owner format direction): identify each old skill and its reviewed scope/action, each actual overlapping current skill and role, and compare concrete decisions with examples before recommending retention, migration, deletion or a current-contract extension. Evidence is subordinate to those three review-facing sections; opaque inventory counts alone do not satisfy them.

Checks on 2026-12-05 pass: template/report/anchor/manifest links, full O/N coverage (4 old, 10 current, 12 three-column comparison rows), unchanged snapshot freshness (3259 assets / 17667 references), backlog, design/model, library-link direction and diff checks. Independent audit corrected one over-specific attribution to app-command-layer: it supplies naming/nested-pipeline constraints, while base/stack implementations own record formats and severity. No remaining findings; the reviewer independently confirmed traceability, examples, verbatim retained evidence/limits, source links, fresh snapshot and four-path scope. No new runtime behavior is introduced; earlier logging test/probe results remain dated evidence, and runtime/masking suites were not rerun for this formatting correction. [PR #365](https://github.com/InsonusK/ai-skills/pull/365) publishes all four correction patches without omissions or truncation.

## Accepted preparation — application logging

Branch/worktree `wp-legacy-migration-logging-review` starts from accepted cache stage `d828e26ec725cc0c7268c2e06e4929cab6ab418a`. Review Go and .NET logging solutions, Python CLI logging portions and the coordinated shared policy together. The full Python CLI solution is not classified through its logging subset.

| Exact planned path | Treatment / purpose |
|---|---|
| `library/architecture/test/legacy-migration/reviews/logging.md` | New requirement/source comparison, useful differences, recommendations and verification limits across the three stacks |
| `library/architecture/test/legacy-migration/STATUS.md` | Record accepted cache merges, logging scope, decisions and stage checks |
| `library/architecture/test/legacy-migration/reviews/cache.md` | Record actual owner acceptance of the preceding group |
| `library/architecture/docs/legacy-architecture.md` | Link the next direction review |
| `library/architecture/docs/service/backlog/legacy-architecture-retirement.md` | Expose accepted cache and logging comparison progress |
| `library/architecture/docs/service/backlog/develop-guidance-migration.md` | Own shared logging-policy dispositions and preserved control/configuration questions |
| `library/architecture/docs/service/backlog/README.md` | Reflect the active logging decision work without marking the WP complete |

Initial logging-stage scope is seven documentation paths; the format correction adds the template, so the resulting aggregate will contain eight when merged. Both stay within 150; no old skill/template/runtime, current VP or readiness change. Consumer/source snapshots should remain fresh. This comparison does not authorize deleting still-referenced old sources or modernizing old backends. Runtime follow-up for an accepted missing capability is separate from preservation/removal decisions.

The [logging comparison](reviews/logging.md) records 17 source files/portions, a requirement table and per-source outcomes.

- D15: Current base/payload logging reworks most old responsibilities. Retire obsolete procedures only after source-consumer/provenance clearance; reviewing Python logging does not retire the whole CLI.
- D16: Reject caught-exception-is-Critical and blanket instrumentation rules. Use current command/error/entry owners and safe attributes. Do not modernize old runtime examples just to keep the abandoned backend alive.
- D17 (registry conclusion revised by D19/D20): Standard root filters and explicit event attributes work, but writing a field is not a named/stable registry. Preserve O2 registry governance explicitly; category settings and automatic native-ID bridging remain separate choices.
- F5 (owner review): Accept those logging-control and privacy-policy dispositions before deleting their only source or changing a published current contract. The development-migration card owns this decision record; no new runtime release is implicitly selected.

Checks on 2026-12-03 pass: unchanged snapshot freshness (3259 source assets / 17667 references), all nine audit regressions, backlog, design/model, library-link direction, source/report links and diff checks. Independent audit found no substantive issue: all seven changed documents and 17 old files/portions were checked against current contracts, including privacy/debug controls and source-clearance limits. The reviewer independently confirmed the four reference counts and .NET probe, and passed links, unchanged snapshot, nine regressions, Go three packages, Python 14 tests and .NET 12+3+22 tests. [PR #363](https://github.com/InsonusK/ai-skills/pull/363) exposes all seven file patches without omissions or truncation. Runtime evidence: current base logging/configuration checks pass in Go, .NET and Python. A temporary .NET probe confirms standard category filters work when explicitly composed, automatic EventId/scope values are not written, and an explicit `event_id` attribute is written. This is not a new mask or sink conformance test.

## Accepted direction — cache

| Exact changed path in this review correction | Treatment / purpose |
|---|---|
| `library/architecture/docs/legacy-architecture.md` | Define the cross-stack review unit and bounded direction rule |
| `library/architecture/test/legacy-migration/reviews/go-cache.md` | Remove the former stack-specific report path; findings move into the shared report |
| `library/architecture/test/legacy-migration/reviews/cache.md` | Add the shared comparison: Go implementation, .NET planning evidence and Python absence of a counterpart; retain detailed Go evidence |
| `library/architecture/docs/service/backlog/cache-storage-delivery.md` | Route Go implementation and .NET design input to the future storage task |
| `library/architecture/docs/service/backlog/cache-data-delivery.md` | Route Go cache-aside behavior and explicit stack gaps to the future policy/composition task |
| `library/architecture/docs/service/backlog/legacy-architecture-retirement.md` | Require three-stack comparison and per-source dispositions |
| `library/architecture/docs/service/backlog/README.md` | Expose the cross-stack direction method in the existing WP queue |
| `library/architecture/test/legacy-migration/STATUS.md` | Record the review correction, decisions, checks and acceptance |

Scope: eight changed paths against #361's head, counting the report rename as delete + add, within the 150-path limit. The resulting aggregate still has seven documentation paths against the package. Old source/template/example bytes, current VP contracts and readiness remain unchanged; report links are audit evidence rather than new executable consumers. The inventory baseline must remain fresh.

### Decisions

- D10 (owner direction): Retire blanket keep/delete approaches. Apply preservation, requirement comparison and cutover decisions to actual sources; Angular/Ansible stay outside Go/.NET/Python retirement.
- D11: Preserve Go's eight-file cache solution and relevant example input for the existing cache-storage and external-data-cache tasks. Do not repair its old runtime or infer that the entire plateau/dependencies have been reviewed.
- D12: Record source ambiguities, limits and missing coverage explicitly. Current construction/interface/layer owners already cover general structural responsibilities.
- D13 (owner direction): Review by architectural responsibility across Go, Python and .NET, with shared requirements, stack differences and separate source dispositions in one group. An absent counterpart is a finding, not a failed obligation to find three identically named skills.
- D14: Preserve .NET's planned Redis/InMemory typed-port and loss-tolerance rationale as future cache-storage input. Re-evaluate the broad engine-API rationale against selected requirements. Empty infrastructure scaffolding, HTTP “cacheable” wording and test engine tags are not delivered cache mechanisms. Python has no cache source to retire; its CLI/packaging disposition is outside this direction.
- F4 (existing future-task fork): Cache composition and storage admission/variant selection remain with the two existing cache tasks. This review adopts no attachment API and changes no current VP.

### Verification and acceptance

The initial Go proposal passed all 11 existing domain-service scenarios (50 steps), using `-count=1` with Go 1.26.11; the independent reviewer repeated them with `-mod=readonly`. They use in-memory fakes and do not test Redis or failure-policy/TTL conformance. The Go cache adapters repeated in three plateaus have identical source hashes. No old .NET/Python cache example exists to run; unrelated runtime builds would not validate this capability.

Expanded checks on 2026-12-03 pass: unchanged snapshot freshness (3259 assets / 17667 local references), all nine audit regressions, backlog/design/library-link gates, diff checks and the shared report's source links/anchors. Fresh-eyes audit found no remaining issues: the reviewer checked all eight correction paths, independently confirmed the three-stack discovery, planned-versus-implemented distinction, duplicate Go adapter hashes, shared-report links and unchanged runtime/VP sources, and independently passed snapshot freshness plus all nine regressions. See the [shared cache review](reviews/cache.md). The owner accepted the cache preservation group by merging #362/#361. The WP remains open.

## Historical stage-1 record

## Scope and artifact plan

Base: develop at `4e7d63a3`, after owner acceptance of wp-refactoring and the three corrective packages. Package branch: `wp-legacy-migration`. Stage branch/worktree: `wp-legacy-migration-step-1`. The [anchor](../../docs/legacy-architecture.md) is proposed for review; no bulk migration has started.

| Artifact | Treatment | Purpose |
|---|---|---|
| docs/legacy-architecture.md | New | Short execution contract, retained scope, proposed destinations, invariants and real forks |
| test/legacy-migration/audit.py | Copy and modify | Recover scanner from closed PR #326 (`5d843e32`); use current registry paths, development map and stronger integrity checks |
| development-map.json | New | Curated source/destination/gate record for every old development skill |
| inventory.json, ordered path-table and root shards | New derived evidence | Exact source hashes, ownership, dispositions, consumers, reference fingerprint; expanded queries remain available |
| README.md, test_audit.py, STATUS.md | New | Invocation, regression verification, evidence and review manifest |
| docs/README.md, test/README.md, retirement task and queue | Modify | Discoverable audit and accurate remaining decision state |
| Old source trees, current runtime deliveries and generated skills | Retain unchanged | Stage 1 has no migration/removal/behavior change |

All artifacts above belong to stage 1. Later stages are proposed in the anchor; their exact path lists, classification (copy/move, semantic repair, metadata or removal), dependency closure and <=150-path budget must be recorded in a stage manifest before implementation. Stage branches target the package branch; the owner merges them. No aggregate PR to develop is ready until the agreed package scope is complete.

## Decisions log

- D1: Include all six actual legacy architecture roots plus common-workflow/develop; no family or support asset is omitted because it lacks a Service counterpart.
- D2: Recreate the paused audit in architecture/test, preserving PR/commit provenance, rather than revive its old refactoring branch or historical report paths.
- D3: Use existing kind registry paths for candidate discovery. Similar names and planned rows remain comparison leads, never replacement proof.
- D4: Keep full source/ownership/consumer-set evidence in small shared-table/root snapshots; rebuild detailed reference records with count/fingerprint verification and expanded queries. This avoids a 25,000-line generated reference dump dominating review. Published comparison initially omitted two large JSON patches; path tables and large-root file rows are now chunked into reviewable files.
- D5: Record old Go route prose and logging-level guidance as semantic work before any move that would perpetuate conflicts. The vp-diagrams/treeView reconciliation is already delivered.
- D6: Keep task cards as requirement owners; do not reopen the three completed corrective packages or advance ADR normalization before its transition gate.
- D7 (owner review, 2026-12-03): Replace automatic old-authoring relocation with an explicit stage 2a for per-skill/per-rule merge, rewrite, remove or retain decisions. The anchor contains an initial comparison of all 12 old design skills; the old Solution/Plateau creation pipeline is not the current Service standard. Implementation in 2b waits for accepted dispositions, owned-asset treatment and consumer/cutover evidence.
- D8 (owner review, 2026-12-03): Split former steps 4 and 5 into independently reviewable Go-route, logging, client-consumer and retained .NET test-layout work; make steps 6 and 7 explicit removal and ADR-metadata operations under their existing cards.
- D9 (owner request, 2026-12-03): Add explicit stage 8 for WP closure: remove execution-only files, preserve permanent contracts/checks and minimal acceptance evidence, then update actual task/package statuses and backlog; Completed requires fulfilled criteria and owner acceptance.
- F1 (owner review): Published-path compatibility and the first cutover policy; recommend a staged window without duplicate skill identities.
- F2 (owner review): Retained scope and proposed authoring/development owners; recommend retaining unmatched families and backend/CLI contracts rather than adding future VP delivery to this package.
- F3 (owner review): Surviving server-owned Go consumers and any logging semantic change; preserve adopted current route/test behavior.

## Review manifest

| Stage | PR / target | Merged revision | Checked scope | Result |
|---|---|---|---|---|
| 1 — audit and anchor | [PR #355](https://github.com/InsonusK/ai-skills/pull/355) into wp-legacy-migration, including [#356](https://github.com/InsonusK/ai-skills/pull/356) / [#357](https://github.com/InsonusK/ai-skills/pull/357) | `dc2c4b3e57574b9a37a80d94fac656cb1c00df43` | Seven source roots; no source changes or removals | Owner merged; execution method subsequently clarified above |
| Cache direction — Go, Python, .NET | [PR #361](https://github.com/InsonusK/ai-skills/pull/361) into wp-legacy-migration; [review correction #362](https://github.com/InsonusK/ai-skills/pull/362) into its head | `d828e26ec725cc0c7268c2e06e4929cab6ab418a` (#361), including `33619a202442a3f027daf7544be6960d05850f60` (#362) | Seven aggregate documentation paths; eight correction paths listed above; old sources unchanged | Owner accepted and merged; future cache input remains discoverable |
| Application logging — Go, Python, .NET | [PR #363](https://github.com/InsonusK/ai-skills/pull/363) into wp-legacy-migration | `3f0f62525c1177208a14402534e376e89a5dfbff` | Seven initial documentation paths; eight after the format correction; 17 source files/portions compared | Owner accepted and merged #363; registry transfer remains pending |
| Preparation format — logging correction | [Review PR #365](https://github.com/InsonusK/ai-skills/pull/365) into #363 head | `ab248101b965b64119d2dc92324fd87d39978821` | Four format-correction paths; 4 old/10 current skill entries and 12 original comparison rows | Owner merged #365; registry findings revised in the next correction |
| O2 registry governance correction | [Review PR #366](https://github.com/InsonusK/ai-skills/pull/366) into #363 head | `3771d9c644093ee62db88b4632aea316e219a41e` | Four documentation paths, 13 delta rows, five legacy named event IDs preserved | Owner merged #366; registry requirement retained |
| Русский язык и понятность | [PR #369](https://github.com/InsonusK/ai-skills/pull/369) в ветку #363 | `5301a9923733cf1a9606779bd54c0be9ef5cf32b` | Четыре документа: шаблон, текущий разбор, ссылка на русский заголовок и журнал | Владелец принял и влил #369; затем #363 |
| Защита от одновременного изменения — Go, Python, .NET | [PR #370](https://github.com/InsonusK/ai-skills/pull/370) в `wp-legacy-migration` | `7e8fcbc34eefe7f9bd4148b00e22936ad9a754e6` | Шесть документов, 3 старых / 7 текущих скилов, 15 сравнений; исходники не меняются | Владелец принял и влил #370; исполнение выводов отдельно |
| Отклонённый архивный вариант кеширования | [PR #371](https://github.com/InsonusK/ai-skills/pull/371) в `wp-legacy-migration` | Не влит | 79 файлов / 87 путей с двойным учётом переносов; 8 исходников и 8 фрагментов сохранены | Владелец отклонил подход; #371 draft, исправляется в #372 |
| Извлечение cache-идей в draft и удаление обработанного | [PR #372](https://github.com/InsonusK/ai-skills/pull/372) в ветку #371 | Не влит | 86 путей исправления / 73 совокупных; 26 источников, 17 удалённых описаний; без реализации VP | Проверено и независимо прочитано; ожидает принятия владельцем |

## Review correction — 2026-12-03

Branch/worktree: `wp-legacy-migration-step-1-review`, based on the reviewed PR #355 head `d1e0bb28`; [correction PR #356](https://github.com/InsonusK/ai-skills/pull/356) targets `wp-legacy-migration-step-1`. The published correction comparison contains all 10 changed paths with no omitted file patches. The owner requested semantic classification before old-authoring migration and clarification of former steps 4–7. The anchor, retirement task and generated authoring policies are aligned with that request; no skill source or runnable delivery changes. Earlier 2026-12-02 results below remain historical evidence, not a claim that the revised review diff was tested then.

Correction checks: the audit freshness/link gate and all nine scanner tests pass; backlog and architecture design gates pass; a source/ownership/consumer comparison confirms identical source bytes, owned-file records, consumer sets and full reference fingerprint. The initial comparison covers exactly all 12 old design skills once. Separate fresh-eyes review found no blocking issue and independently passed the nine tests plus freshness/link gate. Its note that old maps already allow planned chosen realizations is now explicit in the preliminary comparison. The corrected per-skill table is a proposal for stage 2a, not approval of individual removals or adoption of new authoring procedures.

## Closure-plan addition — 2026-12-03

The owner merged correction PR #356 into the stage-1 head. This addition uses `wp-legacy-migration-step-1-review-closeout` from that updated head (`9d3d211a`) and targets `wp-legacy-migration-step-1`. It adds stage 8 and cleanup/status/backlog acceptance details only; WP execution and completion remain pending. Checks: report freshness/link validation, backlog consistency and diff checks pass; separate fresh-eyes review found no issues. The addition changes two documentation files only.

## Verification

Verified on 2026-12-02:

- `python3 library/architecture/test/legacy-migration/audit.py` passes: seven roots, 3259 assets, 680 skill entry points, 720 ownership units and 17667 reference records; snapshot freshness and report links/anchors pass; no removal is eligible.
- `python3 library/architecture/test/legacy-migration/test_audit.py` passes all nine tests. Coverage includes missing/duplicate assets, invalid owners/dispositions, unproved removal, nonexistent replacements/consumers, source hashes/root coverage, current kind-registry candidate discovery, lossless ownership/consumer serialization, link-dependency failure, name-only and relative/wiki/import consumers, quoted/commented ancestor YAML selections and history ownership.
- `python3 library/architecture/test/check-architecture-backlog.py` and `python3 library/architecture/test/design-rethink/check.py` pass: 40 cards, 37 features, 26 choices, current views and authoring/layout checks remain consistent.
- Locked Mermaid setup and full `bash test/test.sh` pass, including all repository gates and sync of 817 skills to two targets. After the last scanner-only corrections, the nine audit tests and default audit gate were repeated successfully; the independent reviewer repeated them as well. Temporary dependency/sync outputs are ignored worktree artifacts.
- The required separate fresh-eyes audit found an old layering contract incorrectly labeled as a replacement candidate and missing quoted/commented ancestor YAML selection support. Both were corrected with regression coverage; the reviewer confirmed the fixes with no new findings.
- The complete stage scope is 33 changed paths, all under architecture documentation/verification, within the 150-path budget. `git diff --check` passes. The published GitHub comparison exposes all 33 file patches with none omitted; path/root chunking is covered by size and exact-coverage assertions. The independent reviewer additionally verified a complete round-trip of all 3259 file records and 720 unit records after chunking. No old source, runtime example, template, conformance scenario or generated skill is changed.

Runtime builds are not required for this audit because delivered code/templates/scenarios are unchanged; no behavioral replacement is claimed. External repository selections and remote master content remain unknown, as recorded in the anchor. Full package acceptance, bulk migration, removals and ADR normalization remain pending owner review and later separately merged stages.
