using Microsoft.VisualStudio.TestTools.UnitTesting;
using OrderPricing;

namespace OrderPricing.Tests;

[TestClass]
public class PriceCalculatorTests
{
    [TestMethod]
    public void RegularOrder_1000WithoutLoyalty_TotalIs1300()
    {
        // Arrange: данные и ожидание, рассчитанное по требованиям.
        decimal subtotal = 1000m;
        decimal expected = 1300m;

        // Act: один вызов проверяемого поведения.
        decimal actual = PriceCalculator.CalculateTotal(subtotal, false, false);

        // Assert: сравнение ожидания и результата.
        Assert.AreEqual(expected, actual);
    }

    // Добавьте собственные тесты. Исходный модуль менять нельзя.
    [TestMethod]
    public void LoyaltyCard_1000_ReducesGoodsBy10Percent()
    {
        decimal expected = 1200m;

        decimal actual = PriceCalculator.CalculateTotal(1000m, true, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void SubtotalBelowDiscountThreshold_4999_99_NoDiscount()
    {
        decimal expected = 4999.99m;

        decimal actual = PriceCalculator.CalculateTotal(4999.99m, false, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void SubtotalAtDiscountThreshold_5000_Applies5Percent()
    {
        decimal expected = 4750m;

        decimal actual = PriceCalculator.CalculateTotal(5000m, false, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void SubtotalAboveDiscountThreshold_5000_01_Applies5Percent()
    {
        decimal expected = 4750.01m;

        decimal actual = PriceCalculator.CalculateTotal(5000.01m, false, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void SubtotalBelowFreeDeliveryThreshold_3999_99_Adds300()
    {
        decimal expected = 4299.99m;

        decimal actual = PriceCalculator.CalculateTotal(3999.99m, false, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void SubtotalAtFreeDeliveryThreshold_4000_FreeStandardDelivery()
    {
        decimal expected = 4000m;

        decimal actual = PriceCalculator.CalculateTotal(4000m, false, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void ExpressDelivery_1000_Adds500()
    {
        decimal expected = 1500m;

        decimal actual = PriceCalculator.CalculateTotal(1000m, false, true);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void ExpressDelivery_4000_Adds500EvenWhenStandardDeliveryIsFree()
    {
        decimal expected = 4500m;

        decimal actual = PriceCalculator.CalculateTotal(4000m, false, true);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void LoyaltyAndAmountDiscount_6000_UsesOnly10Percent()
    {
        decimal expected = 5400m;

        decimal actual = PriceCalculator.CalculateTotal(6000m, true, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void LoyaltyDiscount_100_05_RoundsAwayFromZero()
    {
        decimal expected = 390.05m;

        decimal actual = PriceCalculator.CalculateTotal(100.05m, true, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void SubtotalNegative_ThrowsArgumentOutOfRangeException()
    {
        Assert.ThrowsException<ArgumentOutOfRangeException>(
            () => PriceCalculator.CalculateTotal(-0.01m, false, false));
    }

    [TestMethod]
    public void SubtotalZero_RegularDelivery_TotalIs300()
    {
        decimal expected = 300m;

        decimal actual = PriceCalculator.CalculateTotal(0m, false, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void SubtotalAtMaximum_100000_IsAllowed()
    {
        decimal expected = 95000m;

        decimal actual = PriceCalculator.CalculateTotal(100000m, false, false);

        Assert.AreEqual(expected, actual);
    }

    [TestMethod]
    public void SubtotalAboveMaximum_ThrowsArgumentOutOfRangeException()
    {
        Assert.ThrowsException<ArgumentOutOfRangeException>(
            () => PriceCalculator.CalculateTotal(100000.01m, false, false));
    }
}
