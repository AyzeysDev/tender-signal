using TenderSignal.ScoringEngine;
using Xunit;

namespace TenderSignal.ScoringEngine.Tests;

public sealed class ClosingDateEligibilityRuleTests
{
    private static readonly DateTimeOffset Now = new(2026, 6, 25, 0, 0, 0, TimeSpan.Zero);
    private readonly ClosingDateEligibilityRule _rule = new();

    [Fact]
    public void Pass_when_closing_date_is_in_the_future()
    {
        var result = _rule.Evaluate(new ClosingDateContext(Now.AddDays(10), Now));

        Assert.Equal(EligibilityGateResult.Pass, result);
    }

    [Fact]
    public void Fail_when_closing_date_has_passed()
    {
        var result = _rule.Evaluate(new ClosingDateContext(Now.AddDays(-1), Now));

        Assert.Equal(EligibilityGateResult.Fail, result);
    }

    [Fact]
    public void Requires_confirmation_when_closing_date_is_unknown()
    {
        var result = _rule.Evaluate(new ClosingDateContext(null, Now));

        Assert.Equal(EligibilityGateResult.RequiresConfirmation, result);
    }
}
