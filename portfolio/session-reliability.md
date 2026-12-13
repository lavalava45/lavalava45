# 01 — Long-Running AI Session Reliability

**Focus:** durable state, concurrency, context handoff, and recovery.

## Problem

Long-running AI workflows need to survive editor remounts, delayed responses, interrupted writes, and process restarts. A lost acknowledgement can strand a task; replaying an uncertain action can duplicate it. Presentation order alone is not enough to establish which question owns a response.

## Approach

I use AI-assisted implementation and review to trace each failure to its state owner, define invariants, and turn the failure into a reproducible regression. The changes preserve existing permission and recovery boundaries rather than introduce a parallel automation path.

- Serialize shared write-ahead-log (WAL) publications so independent operations cannot overwrite each other's acknowledged state.
- Bind handoff responses to durable question and generation identities.
- Recover an unavailable editor before dispatch, while preserving user edits and refusing duplicate sends after dispatch.
- Deduplicate damaged-journal warnings without masking new damage or genuine repair failures.

## Verified outcomes

| Accepted change | Engineering result |
| --- | --- |
| [#2479](https://github.com/totec448-spec/chat-on-steroids/pull/2479) | Concurrent continuation tokens retain their durable records; restart and duplicate-dispatch regressions. |
| [#2477](https://github.com/totec448-spec/chat-on-steroids/pull/2477) | Handoff capture respects question ownership despite late responses. |
| [#2493](https://github.com/totec448-spec/chat-on-steroids/pull/2493) | Proven older finals no longer invalidate a current complete handoff; ambiguous ownership remains protected. |
| [#2330](https://github.com/totec448-spec/chat-on-steroids/pull/2330) | Automatic handoff survives a temporary composer remount without replaying Send. |
| [#2506](https://github.com/totec448-spec/chat-on-steroids/pull/2506) | Journal warning suppression remains sensitive to real changes in damage. |
| [#388](https://github.com/totec448-spec/chat-on-steroids/pull/388) | Editable handoff content policy, with continuation identity retained by the application. |

## Validation and boundaries

The merged PRs contain deterministic regression tests, descriptions of failure conditions, review history, and CI results. They establish specific repaired behaviors, not a guarantee of uninterrupted execution across every provider or browser change.

**My role:** defining failure scenarios, specifying recovery and safety invariants, coordinating AI-assisted changes, reviewing evidence, and submitting independent upstream fixes.

[Back to profile and case studies](https://github.com/lavalava45)
