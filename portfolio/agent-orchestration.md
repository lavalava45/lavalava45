# 02 — Autonomous Agent Orchestration

**Focus:** human-directed goals, task decomposition, independent review, and authority boundaries.

## Problem

An agent can continue acting on a stale objective, mistake a partially saved request for an active instruction, or carry a pending action into the wrong conversation. More autonomy is useful only when the system can distinguish authorized work from stale or ambiguous state.

## Approach

My development workflow separates the human objective, implementation, independent review, and acceptance evidence. Agents are used to investigate and implement changes, while scope, risk, and completion criteria remain explicit.

- Persist an Off fence before accepting a named Goal/Loop objective; enable automation only after the required state is durable.
- Preserve interrupted saves through context handoff without activating unaccepted work.
- Bind an automatic Continue to the exact conversation and current obligation; reject revoked or ambiguous work rather than replay it.
- Use targeted regression tests and independent review to challenge claims of completion.

## Verified outcomes

| Accepted change | Engineering result |
| --- | --- |
| [#2347](https://github.com/totec448-spec/chat-on-steroids/pull/2347) | Named automation saves remain Off until objective and reply state are durable. |
| [#2496](https://github.com/totec448-spec/chat-on-steroids/pull/2496) | Interrupted named saves retain their safety fences through Compact & Resume. |
| [#2491](https://github.com/totec448-spec/chat-on-steroids/pull/2491) | After-Stop Continue cannot silently follow a session to another conversation. |
| [#869](https://github.com/totec448-spec/chat-on-steroids/pull/869) | Model discovery respects command-owned browser tabs. |

## Related research: Convergence Guard

[Convergence Guard](https://github.com/lavalava45/convergence-guard) is my public Agent Skill project for difficult decision-analysis tasks. It explores isolated causal search, independent screening, stress testing, and explicit insufficient-evidence outcomes. Its published benchmark discusses implementation limitations, cost, and alternatives; it is not evidence that more agents always yield better decisions.

## Validation and boundaries

The accepted changes contain fail-first regressions and public review history. These tests validate application behavior under defined conditions; they do not prove that an external language model always follows an instruction.

**My role:** specifying human control and completion criteria, organizing agent responsibilities, and evaluating the resulting implementation against explicit evidence.

[Back to profile and case studies](https://github.com/lavalava45)
