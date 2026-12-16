# Arch Loop

**Версия workflow: 7.0.1** — [VERSION](VERSION) · [CHANGELOG](CHANGELOG.md).

Навыки для агентов, которые запускают архитектурно-осмысленный цикл улучшения репозитория: review -> plan -> fix -> verify -> learn.

Это state machine поверх Superpowers и arch-rules для выбора обоснованных исправлений, записи рисков и сохранения опыта между циклами.

## Зачем Это Нужно

Когда проект развивается через агентов, легко получить странное состояние:

- код вроде работает;
- тесты иногда зелёные;
- агент уверенно говорит, что всё нормально;
- но непонятно, где архитектурные границы, какие риски остались и почему конкретные правки были сделаны.

`arch-loop` закрывает работу:

> Я хочу дать агенту репозиторий и попросить его улучшать код не хаотично, а по циклу: сначала понять контекст и правила, потом найти реальные проблемы, потом спланировать bounded fixes, потом починить только разумное, всё проверить и записать, что осталось.

Цель не в том, чтобы агент “причесал” весь проект. Цель в том, чтобы он двигался маленькими проверяемыми циклами и не превращал review в вкусовщину или бесконечный рефакторинг.

## Что Внутри

Пакет намеренно разбит на маленькие skills:

- `arch-loop` - тонкий orchestrator/state machine цикла.
- `arch-memory` - project-local память повторяющихся уроков.
- `arch-orientation` - поиск настоящего repo root, source of truth, active paths и test surface.
- `arch-legacy-discovery` - ограниченный поиск мёртвого кода и лишних зависимостей; отдельный read-only инструмент.
- `arch-scope-filter` - самостоятельная методика Парето и пяти шагов; обязательный вызов S5 перед финальным планом.
- `arch-review` - severity-ranked review с разделением `fix-now`, `log-only`, `blocked`.
- `arch-fix` - bounded repair через TDD и architecture gates.
- `arch-product-review` - независимое продуктовое ревью пользовательского сценария, ожиданий vs реальности и полноты UX/CLI состояний.
- `arch-ledger` - восстановление и сохранение исходных review receipts, история решений и checkpoint со ссылками на finding ID.
- `arch-context` — определение применимости выбранного baseline и Architecture Context Map.
- `arch-slice-planning` — применение правил к плану и срезам.
- `arch-implementation-review` — архитектурное ревью по применимым правилам.

Контекст использует смысловые условия применимости (`appliesWhen`) и тип знания (`kind`), когда они присутствуют в закреплённом каталоге. Для конкретной задачи формирует компактные представления решений, срезов, ограничений реализации и доказательств ревью. Эти представления ссылаются на один Architecture Context Map; правила остаются независимыми от стадий workflow.

Все 12 скиллов поставляются из одного репозитория. Context, Slice Planning и Implementation Review допускают самостоятельный вызов по своему контракту. Для полного цикла обязательна точка входа `arch-loop`.

Важный принцип: `arch-loop` не должен становиться god-skill. Он только управляет переходами state machine. Работу делают узкие skills.

## Режимы работы

| Команда | Маршрут |
| --- | --- |
| «Поревьюй» / «поревьюй ещё раз» | восстановить контекст → S9 → S10 → S11 → S12 |
| «Арх луп» / явно порученный полный цикл | S0–S8 → S9 → S10 → S11; продолжение в рамках полномочий либо S12 |
| «Следующий виток» | восстановить checkpoint, S1 и последующие стадии |
| Возобновить прерванную запись | восстановить исходные receipts/ID → S10 → S11 |
| Обычная разработка | штатные проверки и правила целевого проекта |

S9 выполняет два независимых контура: архитектура и code review (`arch-review` + `arch-implementation-review` в одном контуре), продукт (`arch-product-review`: пользовательская задача, смысловая оценка и публичные сценарии, включая agent workflows). Оба используют общий [структурированный контракт ревью](skills/arch-review/references/review-artifact.md). S4 использует этот же контракт для исходных findings. Для review-only обязательный план разработки отсутствует; S2 финализирует контекст проверки. Ревью не предоставляет полномочий исправлять продукт.

```mermaid
flowchart TD
    Context[Контекст S0-S2] -->|Явное ревью| S9[S9]
    Context -->|Полный цикл| Work[S3-S8]
    Work --> S9
    S9 --> Arch[Architecture]
    S9 --> Product[Product]
    Arch --> S10[S10 Ledger]
    Product --> S10
    S10 --> S11[S11 Learn]
    S11 --> S12[S12 Stop / checkpoint]
    S11 -->|Разрешённое продолжение полного цикла| Work
```

Каждая терминальная попытка S9 проходит S10 и S11, включая FAIL, BLOCKED и NOT_RUN. Оба независимых контура должны подтвердить PASS для приёмки; открытые P0–P2 и недостающие обязательные доказательства исключают PASS. Сохраняются исходные JSON receipts, ссылки в ledger и результат обучения. Ревью изменений фиксирует base, candidate и исключения; ревью репозитория фиксирует snapshot и scope. При ошибке записи S10 возобновляется с доступными исходными данными и ID. При утрате данных фиксируется потеря доказательства. Новый вызов ревью получает новые ID. Перед приёмкой сверяются ранее открытые findings в scope: проверенное закрытие, сохранившаяся проблема или явный пробел доказательств. Исключения по scope сохраняются в истории. Ledger хранит ссылки и решения, S11 возвращает уроки через существующий checkpoint. Контракт schema v3 применяется к новым receipts; исторические v1/v2 остаются неизменными на исходных ревизиях. Coverage сверяется с конечным Review Evidence Set из Architecture Context Map. Каноническая таблица переходов находится в [arch-loop](skills/arch-loop/SKILL.md).

Политика интеграции, выпуска и активации принадлежит целевому проекту.

## Зависимости

Пакет не standalone.

Нужно установить:

1. [Superpowers](https://github.com/obra/superpowers)
2. этот repo: [arch-loop](https://github.com/VanDalkvist/arch-loop) (все 12 скиллов).

Также нужен readable architecture baseline:

- preferred: project-pinned rules в целевом проекте;
- fallback: [ai-meatbags/arch-rules](https://github.com/ai-meatbags/arch-rules).

Минимальная поверхность Superpowers:

- `superpowers:using-superpowers`
- `superpowers:brainstorming`
- `superpowers:writing-plans`
- `superpowers:executing-plans`
- `superpowers:test-driven-development`
- `superpowers:verification-before-completion`

Минимальная поверхность arch-rules & review:

- `arch-context`
- `arch-slice-planning`
- `arch-implementation-review`
- `arch-product-review`

## Bootstrap Для Агента

Если агенту дали только ссылку на этот repo, он должен сделать так:

1. Проверить, что Superpowers установлен.
2. Установить или проверить все 12 скиллов из Arch Loop.
3. Найти readable architecture baseline:
   - project-pinned rules;
   - явно указанный baseline URL;
   - иначе [ai-meatbags/arch-rules](https://github.com/ai-meatbags/arch-rules).
4. Проверить наличие всех `arch-*` skills из этого репозитория.
5. Проверить доступность baseline и `arch-context`.
6. Запустить `arch-loop`: для review-only карта финализируется на S2, для improvement — на S3. При возобновлении записи используется маршрут S10.

Fail-fast форма:

```text
Cannot start arch-loop.
Missing: <Superpowers skill | arch-rules skill | readable architecture-rules baseline>
Tried: <paths and URLs checked>
Next action: <install dependency or provide baseline URL/path>
```

Нельзя деградировать в обычный review checklist, если не найден baseline или не установлены зависимости.

## Что Чинить, А Что Только Логировать

Чинить:

- P0/P1/P2 defects с реальным impact;
- broken contracts;
- security/privacy/secret issues;
- architecture boundary violations;
- runtime/config validation failures;
- missing tests вокруг выбранной правки.

Только логировать:

- стиль;
- вкусовые переименования;
- широкие рефакторы без понятного эффекта;
- “было бы красиво”;
- speculative design;
- unrelated failures, если они не блокируют verification текущего slice.

Блокировать:

- destructive changes;
- внешне видимые действия;
- credential/secret/data migration изменения;
- product или architecture decisions, требующие согласования.

## Установка В Codex

Инструкция для агента:

```text
First ensure Superpowers is installed and that these skills are available: superpowers:using-superpowers, superpowers:writing-plans, superpowers:executing-plans, superpowers:test-driven-development, superpowers:verification-before-completion.
Before running arch-loop, resolve a readable architecture-rules baseline. Prefer project-pinned rules; otherwise use https://github.com/ai-meatbags/arch-rules.
Install all skills from https://github.com/VanDalkvist/arch-loop/tree/main/skills into Codex.
Use the Codex skill-installer flow if available. Install all twelve arch-* skills from the same revision.
Fail fast if Superpowers, required Arch Loop skills, or a readable baseline is missing.
After installation, restart Codex so the skills are discovered.
```

Manual fallback:

```sh
git clone https://github.com/VanDalkvist/arch-loop.git
cd arch-loop
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/arch-* "${CODEX_HOME:-$HOME/.codex}/skills/"
```

## Установка В Claude Code

Сначала установи Superpowers plugin или подтверди эквивалентные Superpowers skills: https://claude.com/plugins/superpowers

Personal install:

```sh
git clone https://github.com/VanDalkvist/arch-loop.git
cd arch-loop
mkdir -p "$HOME/.claude/skills"
cp -R skills/arch-* "$HOME/.claude/skills/"
```

Project install:

```sh
git clone https://github.com/VanDalkvist/arch-loop.git
cd your-project
mkdir -p .claude/skills
cp -R ../arch-loop/skills/arch-* .claude/skills/
```

Claude Code skills documentation: https://code.claude.com/docs/en/skills

## Project Artifacts

По умолчанию skills пишут project-local артефакты:

- memory: `docs/arch-improvement/memory.md` или `.arch-improvement/memory.md`
- ledger: `docs/arch-improvement/review-log.md` или `.arch-improvement/review-log.md`
- исходные JSON-артефакты ревью: `reviews/<reviewId>.json` рядом с выбранным ledger
- plans: `docs/superpowers/plans/YYYY-MM-DD-arch-improvement-cycle-N.md`, если local instructions не говорят иначе

Эти файлы нужны, чтобы следующий цикл не начинался с нуля.

## Проверка

Структурный контракт: Node.js >=22.18, TypeScript, Ajv 8 (Draft 2020-12), native `node:test`. В checkout: `npm install`, затем `npm test`. Проверить конкретный receipt: `npm run validate:receipt -- <receipt.json>`. Семантическая проверка источников, контекста и независимого исполнения остаётся в контракте ревью. [Потоки данных и guides/sensors](docs/review-pipeline.md).


```sh
find skills -name SKILL.md -maxdepth 3 -print
grep -R "<project-specific-name>\|<absolute-home-path>\|<private-user-name>" -n skills docs README.md AGENTS.md scripts || true
```

Для Codex schema validation:

```sh
for skill in skills/arch-*; do
  uv run --with pyyaml python "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" "$skill"
done
```

## License

MIT.
