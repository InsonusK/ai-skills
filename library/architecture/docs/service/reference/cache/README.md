# Сохранённые наработки по кешированию

Здесь хранятся исходные материалы старого Go-решения `solution-cached-db`. Оно выведено из действующего каталога после [принятого сравнения Go, Python и .NET](../../../../test/legacy-migration/reviews/cache.md). Нового cache-VP этот перенос не создаёт. Сохранённые тексты нужны для будущей разработки, а не для сборки или поддержки прежнего приложения.

Кеш хранит результат дорогого вычисления или внешнего вызова, чтобы не повторять работу. В прежнем примере приложение сначала искало ответ о репутации URL в Redis; при промахе вызывало внешний сервис и пыталось сохранить ответ. Отказ необязательного кеша не должен был ломать успешный внешний запрос.

## Что сделано сейчас

- Все восемь файлов прежнего скилла, включая ADR — обоснование выбора интерфейса — перенесены без изменения байтов. Расширение `.txt` отличает исходный документ от действующего скилла; автоматический импорт не регистрирует его старое имя.
- Восемь фрагментов представительного примера скопированы без изменения байтов. Это исходники поведения и тестов, а не самостоятельный запускаемый проект.
- Ссылки из старых документов исправлены. Зависимые шаблоны явно помечают cache-вклад как исторический; записи прежних решений сохраняют прежний смысл. Приближённый по названию текущий VP не подставлен вместо отсутствующего кеширования.
- Старые составные plateau и их копии кода целиком здесь не разбирались. Их прочие обязанности ещё требуют отдельных решений; этот перенос не завершает их удаление. Оставшиеся копии cache-кода не получают поддержки или актуального статуса от наличия этого справочника.

## Где применять полезные требования дальше

[Задача cache storage](../../backlog/cache-storage-delivery.md) отвечает за Redis/InMemory, интерфейс хранения, ключи, сериализацию, настройки и время жизни подключения. [Задача external data cache](../../backlog/cache-data-delivery.md) отвечает за выбор кешируемых вызовов, попадание/промах, допустимость работы при отказе кеша и срок годности данных. Оба владельца должны использовать или явно отклонить сохранённые требования, прежде чем удалять этот справочник.

.NET содержал только план Redis/InMemory: полезны вопросы о типизированном интерфейсе, допустимости потери кеша и выборе API движка. Они сохранены в [принятом сравнении](../../../../test/legacy-migration/reviews/cache.md#net-evidence-and-limits); весь .NET-план этим PR не удаляется. У старого Python соответствующего cache-решения нет. Общая готовность всех трёх стеков остаётся прежней.

## Исходный скилл Go

Тексты внутри `.txt` являются снимками: их старые пути, ссылки, правила и статусы описывают состояние исходного коммита. Читать их вместе с ограничениями ниже. Они не заменяют текущие правила слоёв и сборки приложения.

| Исходный файл | Сохранённый текст |
|---|---|
| `Implementation/cmd/{service}/main.go.extend.md` | [Implementation/cmd/{service}/main.go.extend.md](go/solution/Implementation/cmd/{service}/main.go.extend.md.txt) |
| `Implementation/internal/config/config.go.extend.md` | [Implementation/internal/config/config.go.extend.md](go/solution/Implementation/internal/config/config.go.extend.md.txt) |
| `Implementation/internal/domain/interfaces/{cache-port}.go.create.md` | [Implementation/internal/domain/interfaces/{cache-port}.go.create.md](go/solution/Implementation/internal/domain/interfaces/{cache-port}.go.create.md.txt) |
| `Implementation/internal/domain/services/{service}.go.extend.md` | [Implementation/internal/domain/services/{service}.go.extend.md](go/solution/Implementation/internal/domain/services/{service}.go.extend.md.txt) |
| `Implementation/internal/infrastructure/{cache}/Package.create.md` | [Implementation/internal/infrastructure/{cache}/Package.create.md](go/solution/Implementation/internal/infrastructure/{cache}/Package.create.md.txt) |
| `Implementation/internal/infrastructure/{cache}/store.go.create.md` | [Implementation/internal/infrastructure/{cache}/store.go.create.md](go/solution/Implementation/internal/infrastructure/{cache}/store.go.create.md.txt) |
| `adr/business-named-port-not-generic-cache.md` | [adr/business-named-port-not-generic-cache.md](go/solution/adr/business-named-port-not-generic-cache.md.txt) |
| `solution-cached-db.skill.md` | [solution-cached-db.skill.md](go/solution/solution-cached-db.skill.md.txt) |

## Фрагменты примера Go

Исходный проект остаётся на прежнем месте до собственного разбора plateau; здесь независимо сохранены материалы, необходимые двум cache-задачам.

- [internal/domain/interfaces/reputation_cache.go](go/example/internal/domain/interfaces/reputation_cache.go.txt)
- [internal/domain/interfaces/reputation.go](go/example/internal/domain/interfaces/reputation.go.txt)
- [internal/domain/services/linkcheck.go](go/example/internal/domain/services/linkcheck.go.txt)
- [internal/infrastructure/reputationcache/store.go](go/example/internal/infrastructure/reputationcache/store.go.txt)
- [internal/domain/services/features/check.feature](go/example/internal/domain/services/features/check.feature.txt)
- [internal/domain/services/test/check_steps_test.go](go/example/internal/domain/services/test/check_steps_test.go.txt)
- [internal/domain/services/test/world_test.go](go/example/internal/domain/services/test/world_test.go.txt)
- [internal/domain/services/test/runner_test.go](go/example/internal/domain/services/test/runner_test.go.txt)

## Ограничения, которые нельзя переносить незаметно

Прежний код не задаёт срок годности/удаление кеша: запись Redis использует `Set(..., raw, 0)`. Префикс ключа ещё не решает вопросы арендатора, параметров вызова и версии формата. Ошибки чтения/записи кеша обрабатываются как допустимый отказ оптимизации, но сценарии используют успешные заглушки: они не доказывают эту политику при реальном отказе Redis. Некоторые ошибки Redis передаются без обещанной адаптации; интерфейс и диагностические исходы нужно определить заново.

Прежний доменный сервис обращался к cache-интерфейсу напрямую. Будущая реализация обязана следовать текущим границам слоёв и правилам добавления VP. Нельзя просто восстановить старую топологию или обернуть сервис другим сервисом. Выбор состава и контракта остаётся в двух задачах выше.

## Прежние опубликованные пути

Старый путь `library/go/architecture/solutions/solution-cached-db.skill/` удалён; совместимой копии с прежним именем нет. Локальные ссылки исправлены, но выборы в других репозиториях не обследованы. Готового нового cache-VP пока нет: автоматическая замена другим хранилищем не предусмотрена. Справочник сохраняет знания до решения двух cache-задач, а не поддерживает прежний способ сборки.

## Происхождение и проверка

Исходный коммит: `7e8fcbc34eefe7f9bd4148b00e22936ad9a754e6`. [Карта происхождения](manifest.json) содержит каждый прежний путь, путь снимка, SHA-256 и обработку всех 52 локальных файлов-потребителей (255 записей ссылок до переноса). Ссылки через каталог-предок и общие selections не являются отдельными приложениями.

Проверка из корня репозитория:

```sh
python3 library/architecture/test/legacy-migration/check_cache_retirement.py
python3 library/architecture/test/legacy-migration/audit.py
```

Проверка сравнивает хеши всех 16 материалов, отсутствие восьми прежних файлов и живых ссылок на них, а также неизменность выбранных исходников примера. Для проверки импорта запускается `aism sync` с конфигурацией `test/ai-skills.yaml`; имя `solution-cached-db` не должно появляться в целях импорта. Сценарии представительного старого примера проверяют только заглушки; они не делают справочник готовым VP.

Это постоянный вход для будущих задач. При закрытии пакета миграции сохранить его вместе с происхождением и ссылками задач; временные журналы исполнения к нему не относятся.
