namespace TenderSignal.ScoringEngine;

/// <summary>
/// Outcome of a deterministic mandatory-eligibility check (Stage 6 of the
/// workflow: closing date passed, required certification absent, panel
/// membership missing, etc.). The LLM may extract the underlying
/// requirement; only this rule evaluator decides PASS/FAIL/UNKNOWN.
/// A <see cref="Fail"/> on any mandatory rule is a hard gate and must
/// override any AI-derived score — it is never a number the model can soften.
/// </summary>
public enum EligibilityGateResult
{
    Pass,
    Fail,
    Unknown,
    RequiresConfirmation
}
