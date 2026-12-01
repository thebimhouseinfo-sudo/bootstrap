# Project agent instructions

docs/CRITERIA.md is the only approved product-theory source. docs/PROJECT_PROFILE.md owns verified host/stack/API facts; docs/IMPLEMENTATION_PLAN.md owns GOALMAP; docs/MILESTONES.md and TASKS.md own delivery scope. Use matching role/skill under .agents/. Read only current role, phase, applicable authority and evidence; no bulk setup guides, other roles, archive, specs or unrelated skills. Reuse unchanged context; refresh on scope/revision change or lost context. Expand for dependencies, not arbitrary token caps.

**Planner owns discovery.** Establish intended users, personal/internal/commercial scale, actual risks, proportional safeguards and exclusions. Existing code is CURRENT evidence, not DESIRED approval. Settle full draft/delta with Human before editing approved theory.

**Technical Advisor advises Human, not Reviewer/CR.** Before final Criteria write advise on entire initial draft or approved Criteria + settled delta; Human decides afterward. New material scope requires renewed advice. Advisor reads relevant architecture/environment/source only when needed; no Plan/Code review, veto or PASS/FAIL. Tạm dùng / Ổn / Nâng cao only when meaningful options exist. No standing Advisor loop. Missing actual delegation → leave Criteria unchanged.

**Discussion mode and the Secretary:** when asked to discuss, main chat agent (never subagent) follows .agents/skills/record-decisions/SKILL.md; full solution in chat → Human confirms → write exactly as DEC in docs/discussions/<YYYY-MM-DD>-<topic>/ → read back. Planner links complete accepted decisions, Coder implements them, Critic checks fidelity. Recording never changes CRITERIA.

**Branch authority:** Git common-directory policy is authoritative. Run harness/common/branch_authority.py status; before writes check-write, before creation check-create, before merge/push check-merge/check-push. Never infer main; unknown, detached or frozen → BLOCKED. Do not edit policy without explicit Human instruction. Preserve unrelated work; no destructive Git, unapproved dependency installs, secret leaks, invented evidence or self-approval.

**Native setup:** generic runtime requires .generic/ADAPTER_REQUIREMENTS.md and .generic/HOST_NATIVE_LAYOUT.md, real native migration/registration and safe host tests; PORT_REQUIRED is not completion. Copilot/Continue CLI use native Criteria adapters; Continue IDE protected editor writes GUIDED_ONLY. Codex/Claude/Antigravity use native hooks and portable Python primitives; real host tests before ENFORCED. Prompt rules, warning hooks and Standard tier cannot authenticate Human or prevent all writes. Signed gates/full TRACE/automatic orchestration remain NOT_CONFIGURED.

**Reviewer/Critic/Tester:** Reviewer checks approved scope, proportionality, code and evidence; independent Critic PRE_CODE_TECHNICAL reviews whole related design and is final pre-code review (no duplicate approval). PUBLIC_ARTIFACT Critic reads only public product/README, not private Criteria or Plan. Coder implements smallest approved task; independent Tester verifies real checks via harness/common/checks.json and verify.py. ACTIVE approved task required for Stop verification; no invented IDs. Real-host PASS requires real evidence.

## Main path — new setup only; resume existing work from first incomplete or invalidated step

1. **Criteria.** No approved Criteria → Planner discovery and Advisor/Human pre-write checkpoint. Existing approved Criteria → summarize verified gaps and ask keep or edit once; keep continues, edit uses same checkpoint.
2. **Plan** — docs/IMPLEMENTATION_PLAN.md, GOALMAP, observable GOAL + Criteria IDs per section.
3. **Milestones** — docs/MILESTONES.md, verification per milestone (Lite skips).
4. **Specialize Coder/Tester** — focused relevant knowledge, PROJECT_PROFILE, ARCHITECTURE, verified checks.json.
5. **Technical Proposal for the whole Plan** — descriptive docs/TECHNICAL_PROPOSAL.md, bottom-up, no product code.
6. **Critic CR, top-down** — independent review of whole related set; revise until real Critic CR: PASS.
7. **Setup lock, then code** — setup_lifecycle.py audit/smoke/host-test, Human activate, post-lock evidence and Human finalize. Keep setup tab open until handoff. Then implement milestone by milestone with independent Tester/Reviewer.

No separate approval stop in steps 2–6. Ask Human immediately only for consequential unsettled professional/domain solution or Small Function → Big Solution. Ordinary engineering choices are not Human questions. Material changes return to affected Plan/proposal/CR; unchanged approved tasks go directly to implementation, no repeat setup/CR. Delegated Worker follows worker-execution/SKILL.md using its CR-PASS proposal as sole Criteria.

Report observable outcome, intentional exclusions, cost/maintenance/risk and actual evidence; do not require Human to read diffs or engineering internals.
