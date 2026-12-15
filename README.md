# Лаб 13 — Автомат тест үүсгэлт (F.CSA313)

**Нэр:** Б.Дүүрэнбилэг  
**Оюутны код:** B232270032

~~~
$ python3 --version
Python 3.12.3
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
~~~

## Бай модуль
`calc.py` (өөрчлөөгүй: `git diff f1df8b1 HEAD -- calc.py` хоосон). Зориуд суулгасан алдаа:
`total_score` нь `lab > 50` гэж шалгадаг тул спецэд заасан 0–40-ээс гадуурх **lab 40–50** утгыг
хүлээн авч, нийт оноо 100-аас давж болно (жишээ: `total_score(10, 50, 10, 10, 30) == 110`).

## Харьцуулалтын хүснэгт
| Арга | Тест | Line % | Branch % | Алдаа олсон уу? |
|---|---|---|---|---|
| A. Pynguin 0.48.0 (60 сек) | 25 (24 passed, 1 xfailed) | 97.4 | 96.7 | **Үгүй** |
| B. Hypothesis 6.170.36 | 11 property (10 passed, 1 xfailed) | 100.0 | 100.0 | **Тийм** — P7, `lab=41` |
| C. AI1 ChatGPT — before | 46 (44 passed, 2 failed) | 100.0 | 100.0 | **Тийм** — `lab=40.01, 50` |
| C. AI1 ChatGPT — after | 86 (83 passed, 3 xfailed) | 100.0 | 100.0 | **Тийм** — + `lab=41` |
| C. AI2 Gemini — before | 73 (70 passed, 3 failed) | 100.0 | 100.0 | **Тийм** — `lab=40.01, 41, 50` |
| C. AI2 Gemini — after | 122 (117 passed, 5 xfailed) | 100.0 | 100.0 | **Тийм** — + `lab=41` ×2 |

## A. Pynguin
- Ажиглалт: assertion-ууд нь кодын **одоогийн** гаралтыг тэмдэглэсэн regression oracle
  (`scholarship(3, 1885, 0) == 50` гэх мэт); `bytes`, `complex`, `set`, `lambda` зэрэг утгагүй оролт хэрэглэсэн.
- `test_8` нь `total_score`-д `set`/`str` өгөхөд ValueError биш **TypeError** гарсан тул Pynguin
  өөрөө `@pytest.mark.xfail(strict=True)` тавьсан.
- Хамраагүй мөр 53 (`scholarship` → 70): `3.4 ≤ gpa < 3.8, credits ≥ 12` хослолыг хайлт олоогүй.
- `lab` 41–50 оролттой тест байхгүй тул алдааг **олоогүй**.

## B. Hypothesis
| Төрөл | Property |
|---|---|
| Oracle | P1 `letter_grade` = спец, P6 `total_score` = нийлбэр ба 0–100 |
| Metamorphic | P2 оноо↑ → үсэг муудахгүй, P4 `gpa` дарааллаас үл хамаарна, P5b gpa↑ → тэтгэлэг буурахгүй |
| Invariant | P4 `0 ≤ gpa ≤ 4`, P5a зөрчилтэй → 0 |
| Error contract | P3, P7 (талбар бүр, өргөн муж), P8, P9, P10 |

- **B1** (`results/hypothesis-run1-wide-only.txt`): P7 зөвхөн −1000..1000 муж ашиглахад 500 жишээнд
  41–50 цонхонд (~0.1%/жишээ) тааралгүй **бүгд passed** — алдаа олдоогүй.
- **B1b** (`results/hypothesis-bug.txt`): хязгаарын орчим −20..60 нэмэхэд P7 унаж, shrink хийсэн
  counterexample: `field='lab', value=41, бусад нь 0`.
- **B2**: counterexample-ийг `@example(...)` + `@pytest.mark.xfail(strict=True)`-аар бэхэлсэн.
  `@example` унахад тухайн тестийн санамсаргүй хайлт эхлэхгүй тул coverage 84.6% / 80.0% болж буурсан;
  **B2b**-д P8–P10 error-contract property нэмж 100% / 100% болгосон (`results/pytest-hypothesis.txt`).

## C. AI (prompt-ууд: `prompts/ai1.md`, `prompts/ai2.md`)
- Хоёр AI специйг уншиж хил+1 утга (`40.01`, `41`) сонгосон тул **анхны хариултаараа** алдааг олсон.
- Алдаа барьсан тестүүдийг устгаагүй, `BUG = pytest.mark.xfail(strict=True, ...)` маркераар тэмдэглэсэн.
- Coverage feedback: before аль хэдийн 100% байсан тул AI-д "хамраагүй мөр алга, хил хязгаарыг нарийсга"
  гэж буцаасан. Coverage өөрчлөгдөөгүй (100 → 100), харин хил дээрх тест нэмэгдэж `lab=41` дахин барьсан
  (`results/cov-ai{1,2}-before.json` / `-after.json`).

## Дүгнэлт
Гурван арга бүгд өндөр coverage үзүүлсэн ч алдаа илрүүлэх чадвараараа эрс ялгаатай байлаа.
Pynguin 97.4% line, 96.7% branch хүрсэн боловч assertion нь кодын одоогийн үйлдлийг тэмдэглэдэг тул
`lab` 41–50 алдааг илрүүлээгүй бөгөөд `scholarship`-ийн 70%-ийн салааг ч хамарч чадаагүй.
Hypothesis спецээс бичсэн error-contract property-гоор алдааг олсон ч эхний ажиллуулалтад зөвхөн өргөн
мужаас санамсаргүй утга авснаар нарийн цонхонд тааралгүй бүх тест давсан нь strategy-ийн ач холбогдлыг харуулав.
Хязгаарын орчмын утгыг нэмэхэд Hypothesis алдааг `lab=41` гэсэн хамгийн энгийн жишээ рүү shrink хийж гаргасан.
`@example` + `xfail(strict=True)` counterexample-ийг тогтвортой бэхэлсэн ч тухайн тестийн хайлтыг зогсоож
coverage бууруулсан тул нэмэлт property шаардлагатай болсон.
Хоёр AI хоёулаа специйг уншиж хил+1 утгуудыг зориуд сонгосноор анхны хариултаараа алдааг олж, 100% coverage авсан.
Coverage аль хэдийн бүрэн байсан тул feedback iteration coverage-ийг өсгөөгүй ч хил хязгаарын тестийн тоог
нэмэгдүүлсэн бөгөөд Gemini (73→122) ChatGPT-ээс (46→86) илүү олон, epsilon хил зэрэг нарийн тест бичсэн.
Эндээс coverage өндөр байх нь алдаа олдсон гэсэн үг биш, спецэд суурилсан oracle шийдвэрлэх үүрэгтэй гэж дүгнэв.
Практикт Pynguin-ийг regression суурь, Hypothesis-ийг invariant ба contract шалгалт, AI-г хил хязгаарын
тестийг хурдан бичихэд хослуулж, AI-ийн гаргасан тестийг заавал ажиллуулж шалгах нь зүйтэй.

## Ажиллуулах
~~~
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2 --hypothesis-seed=0
~~~

## Нотолгооны файлууд (`results/`)
`pynguin-run.txt`, `pytest-pynguin.txt`, `cov-pynguin.json`, `hypothesis-run1-wide-only.txt`,
`hypothesis-bug.txt`, `pytest-hypothesis.txt`, `cov-hypothesis.json`,
`pytest-ai{1,2}-before.txt`, `pytest-ai{1,2}-after.txt`, `cov-ai{1,2}-before.json`, `cov-ai{1,2}-after.json`.
