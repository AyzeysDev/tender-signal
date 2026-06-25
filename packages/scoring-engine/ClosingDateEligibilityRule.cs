namespace TenderSignal.ScoringEngine;

/// <summary>
/// The simplest possible deterministic mandatory gate: has the opportunity's
/// closing date already passed? Included as a concrete, fully implemented
/// example of <see cref="IEligibilityRule{TContext}"/> — every other rule
/// (certification currency, panel membership, location support, etc.)
/// follows this same pure-function shape and is added once the domain
/// model exists.
/// </summary>
public sealed class ClosingDateEligibilityRule : IEligibilityRule<ClosingDateContext>
{
    public string RuleId => "mandatory.closing-date";

    public EligibilityGateResult Evaluate(ClosingDateContext context)
    {
        if (context.ClosingDateUtc is null)
        {
            return EligibilityGateResult.RequiresConfirmation;
        }

        return context.ClosingDateUtc.Value < context.NowUtc
            ? EligibilityGateResult.Fail
            : EligibilityGateResult.Pass;
    }
}

public sealed record ClosingDateContext(DateTimeOffset? ClosingDateUtc, DateTimeOffset NowUtc);
