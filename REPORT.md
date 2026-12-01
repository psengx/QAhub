# Отчет КТ2

ФИО, группа: Коровина Дарья, ИТ-9.24.3-ДН
Коммит: какой коммит о чем речь...

## Выбранные проверки

Кратко, по одной строке на случай: имя теста; subtotal / loyalty / express; ожидание; ID требования; почему выбран этот случай. Можно использовать список или таблицу. Демонстрационный тест пометьте отдельно.

1. `RegularOrder_1000WithoutLoyalty_TotalIs1300` - **демонстрационный тест**, проверка базового сценария

| subtotal 1000 | loyalty=false | express=false | ожидается 1300 ₽ |
| ------------- | ------------- | ------------- | ---------------- |

2. `LoyaltyCard_1000_ReducesGoodsBy10Percent` - R3, проверка скидки по карте

| subtotal 1000 | loyalty=true | express=false | ожидается 1200 ₽ |
| ------------- | ------------ | ------------- | ---------------- |

3. `SubtotalBelowDiscountThreshold_4999_99_NoDiscount` — R2, проверка отсутствия скидки ниже порога.
   
| subtotal 4999,99 | loyalty=false | express=false | ожидается 4999,99 ₽ |
| ---------------- | ------------- | ------------- | ------------------- |

4. `SubtotalAtDiscountThreshold_5000_Applies5Percent` — R2, проверка скидки непосредственно на пороге. 

|subtotal 5000|loyalty=false|express=false|ожидается 4750 ₽|
|---|---|---|---|

5. `SubtotalAboveDiscountThreshold_5000_01_Applies5Percent` — R2, проверка скидки выше порога. 

|subtotal 5000,01|loyalty=false|express=false|ожидается 4750,01 ₽|
|---|---|---|---|

6. `SubtotalBelowFreeDeliveryThreshold_3999_99_Adds300` — R4, проверка платной доставки ниже порога.

|subtotal 3999,99|loyalty=false|express=false|ожидается 4299,99 ₽|
|---|---|---|---|

7. `SubtotalAtFreeDeliveryThreshold_4000_FreeStandardDelivery` — R4, проверка бесплатной доставки на пороге.

|subtotal 4000|loyalty=false|express=false|ожидается 4000 ₽|
|---|---|---|---|

8. `ExpressDelivery_1000_Adds500` — R5, проверка экспресс-доставки на небольшом заказе.

|subtotal 1000|loyalty=false|express=true|ожидается 1500 ₽|
|---|---|---|---|

9. `ExpressDelivery_4000_Adds500EvenWhenStandardDeliveryIsFree` — R5, проверка экспресс-доставки при достижении порога бесплатной обычной доставки.

|subtotal 4000|loyalty=false|express=true|ожидается 4500 ₽|
|---|---|---|---|

10. `LoyaltyAndAmountDiscount_6000_UsesOnly10Percent` — R3, проверка выбора большей скидки вместо сложения.

|subtotal 6000|loyalty=true|express=false|ожидается 5400 ₽|
|---|---|---|---|

11. `LoyaltyDiscount_100_05_RoundsAwayFromZero` — R6, проверка округления суммы после применения скидки.

|subtotal 100,05|loyalty=true|express=false|ожидается 390,05 ₽|
|---|---|---|---|

12. `SubtotalNegative_ThrowsArgumentOutOfRangeException` — R1, проверка значения ниже допустимого диапазона.

|subtotal -0,01|loyalty=false|express=false|ожидается ArgumentOutOfRangeException|
|---|---|---|---|

13. `SubtotalZero_RegularDelivery_TotalIs300` — R1, проверка допустимого нулевого заказа и сохранения стоимости доставки.

|subtotal 0|loyalty=false|express=false|ожидается 300 ₽|
|---|---|---|---|

14. `SubtotalAtMaximum_100000_IsAllowed` — R1, проверка верхней границы допустимого диапазона.

|subtotal 100000|loyalty=false|express=false|ожидается 95000 ₽|
|---|---|---|---|

15. `SubtotalAboveMaximum_ThrowsArgumentOutOfRangeException` — R1, проверка значения выше максимума.

|subtotal 100000,01|loyalty=false|express=false|ожидается ArgumentOutOfRangeException|
|---|---|---|---|


## Найденные дефекты

### Дефект 1. Скидка 5% не применяется на пороге 5000 ₽

- **Нарушенное требование:** R2.
- **Входные данные:** subtotal = 5000; loyalty = false; express = false.
- **Ожидаемый результат и расчёт:** 5000 − 5% = 4750 ₽. Доставка бесплатная.
- **Фактический результат:** 5000 ₽. Скидка не применяется
- **Имя теста:** `SubtotalAtDiscountThreshold_5000_Applies5Percent`

### Дефект 2. Скидки складываются вместо выбора большей

- **Нарушенное требование:** R3
- **Входные данные:** subtotal = 6000; loyalty = true; express = false
- **Ожидаемый результат и расчёт:** применяется только скидка 10%; 6000 − 600 = 5400 ₽
- **Фактический результат:** 5100 ₽. Применяется суммарная скидка 15%.
- **Имя теста:** `LoyaltyAndAmountDiscount_6000_UsesOnly10Percent`.

### Дефект 3. Экспресс-доставка не оплачивается при заказе от 4000 ₽

- **Нарушенное требование:** R5.
- **Входные данные:** subtotal = 4000; loyalty = false; express = true
- **Ожидаемый результат и расчёт:** стоимость товаров 4000 ₽ + экспресс-доставка 500 ₽ = 4500 ₽.
- **Фактический результат:** 4000 ₽. Доставка становится бесплатной
- **Имя теста:** `ExpressDelivery_4000_Adds500EvenWhenStandardDeliveryIsFree`.

## Итог запуска

- **Всего случаев:** 15
- **Прошло:** 12
- **Упало:** 3
- **Путь к TRX:** [`evidence/unit-tests.trx`](evidence/unit-tests.trx)

### Какие группы требований проверены? 

Проверены допустимые границы стоимости, скидка по сумме, скидка постоянного покупателя, обычная и экспресс-доставка, сочетание скидок, округление дробной суммы и обработка недопустимых значений.

### Почему упавшие тесты подтверждают нарушение требований, а не ошибку ваших ожиданий?

Упавшие тесты подтверждают нарушения требований, поскольку ожидаемые результаты рассчитаны самостоятельно по условиям задания, а не получены из проверяемого метода. Падающие проверки обнаруживают расхождение между требуемым поведением и фактическим результатом.