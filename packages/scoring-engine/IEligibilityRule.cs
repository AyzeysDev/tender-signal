namespace TenderSignal.ScoringEngine;

/// <summary>
/// One deterministic mandatory-eligibility check. Implementations must be
/// pure functions of <typeparamref name="TContext"/> — no model calls, no
/// I/O — so they stay unit-testable and auditable independent of any LLM
/// behaviour. Concrete rules (certification currency, closing-date check,
/// panel-membership check, etc.) are added with the Phase 0 implementation
/// ticket once the domain model (Organisation, Opportunity, Requirement)
/// exists in services/control-plane-dotnet.
/// </summary>
public interface IEligibilityRule<in TContext>
{
    string RuleId { get; }

    EligibilityGateResult Evaluate(TContext context);
}
