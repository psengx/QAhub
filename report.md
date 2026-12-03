# КТ № 8. Анализ реальных результатов тестирования браузеров

## 1. Сравнение результатов тестирования

Для анализа использована опубликованная сводка Web Platform Tests (WPT) CSS Flexbox.

**Версии браузеров и даты прогонов:**

- **Chrome:** 160.0.8195.0 — 01.12.2026.
- **Firefox:** 163.0a1 — 01.12.2026.
- **Safari:** 257 preview — 02.12.2026.

Все три браузера тестировались на опубликованных прогонах WPT. При сравнении учитывались только столбцы Chrome, Firefox и Safari.

### Таблица результатов

| №   | Проверка и ссылка                                                                                                                                                   | Chrome | Firefox | Safari |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | ------- | ------ |
| 1   | [align-content-007.htm](https://blitz.is/wpt/css/css-flexbox/align-content-007.htm?tab=results)                                                                     | PASS   | PASS    | FAIL   |
| 2   | [align-content-stretch-rounding.html](https://blitz.is/wpt/css/css-flexbox/align-content-stretch-rounding.html?tab=results)                                         | PASS   | PASS    | PASS   |
| 3   | [align-items-007.html](https://blitz.is/wpt/css/css-flexbox/align-items-007.html?tab=results)                                                                       | PASS   | PASS    | PASS   |
| 4   | [flex-abspos-inset-cross-size-001.html](https://blitz.is/wpt/css/css-flexbox/flex-abspos-inset-cross-size-001.html?tab=results)                                     | PASS   | PASS    | PASS   |
| 5   | [flex-container-line-if-empty-vertical-writing-mode.html](https://blitz.is/wpt/css/css-flexbox/flex-container-line-if-empty-vertical-writing-mode.html?tab=results) | PASS   | FAIL    | PASS   |
| 6   | [flexbox-flex-0-0-0-unitless.html](https://blitz.is/wpt/css/css-flexbox/flexbox_flex-0-0-0-unitless.html?tab=results)                                               | PASS   | PASS    | PASS   |
| 7   | [justify-content-003.htm](https://blitz.is/wpt/css/css-flexbox/justify-content-003.htm?tab=results)                                                                 | PASS   | PASS    | FAIL   |
| 8   | [position-relative-stretch-height-001.html](https://blitz.is/wpt/css/css-flexbox/position-relative-stretch-height-001.html?tab=results)                             | 4/4    | 2/4     | 4/4    |
| 9   | [flex-basis-intrinsics-001.html](https://blitz.is/wpt/css/css-flexbox/flex-basis-intrinsics-001.html?tab=results)                                                   | 12/12  | 12/12   | 12/12  |
| 10  | [flexbox-justifycontent-rtl-001.html](https://blitz.is/wpt/css/css-flexbox/flexbox_justifycontent-rtl-001.html?tab=results)                                         | 12/12  | 12/12   | 12/12  |

## 2. Анализ одного расхождения

Для подробного разбора выбран тест `justify-content-003.htm`

[Ссылка на результат](https://blitz.is/wpt/css/css-flexbox/justify-content-003.htm?tab=results)

**Что проверяется:** работа свойства `justify-content`, которое отвечает за расположение flex-элементов вдоль главной оси контейнера.

**Какого результата ожидает тест:** элементы должны располагаться внутри контейнера в соответствии с заданным способом выравнивания. Результат сравнивается с эталонным изображением.

**Фактические результаты**

|Браузер|Результат|
|---|---|
|Chrome 160.0.8173.0|PASS|
|Firefox 163.0a1|PASS|
|Safari 257 preview|FAIL|

Chrome и Firefox прошли проверку: расположение элементов совпало с ожидаемым. Safari не прошёл тест — результат отображения отличается от эталонного.

## 3. Общий вывод

Результаты показывают, что браузеры могут по-разному обрабатывать CSS Flexbox. Но пока нельзя точно сказать, почему Safari не прошёл тест

Для повторной проверки я бы взяла **Safari 257 preview** и тест [justify-content-003.htm](https://blitz.is/wpt/css/css-flexbox/justify-content-003.htm?tab=results), повторно запустила бы тест и сохранила результат, версию браузера и бахнула скриншот.

- Если снова будет `FAIL`, значит, проблема повторяется.
- Если будет `PASS`, значит, расхождение не удалось повторить и нужно проверить условия тестирования