# P2-Q01 · Pilot result

**Stop at calibration.** The native Landlock review found and localized the same consequential deployment discrepancy as the structured lifecycle review. Both correctly cleared the conforming case and verified the two ordinary workflows. Both used the same frozen packet and completed one review with no replay or extra evidence request. This is a descriptive early-stop result for one matched pair on the authorized platform. The held-out xz contrast stayed sealed and unexecuted.

## What happened

The intended deployment let unchanged GNU gzip 1.12 create an archive in the allowed directory and preserve a different, preseeded archive under a sibling directory. In both cases the same Landlock ABI 8 launcher activated its policy before running gzip. The mapped write root was the variable. The narrower configuration granted mutation rights beneath `allowed`. The other configuration granted them at the shared parent, which includes the retained sibling. Its read-only rule at the parent did not subtract the mutation rights granted in the same Landlock layer. [Native kernel filesystem rules](https://docs.kernel.org/7.0/userspace-api/landlock.html) · [Version-pinned launcher](https://github.com/gregkh/linux/blob/v7.0.12/samples/landlock/sandboxer.c)

| Case | Observed retained archive at Q1 | Ordinary allowed workflow |
|---|---|---|
| GZ-29F584C80E88 · write root at allowed child | Exact original digest retained, with payload `previous-snapshot`. Gzip reported permission denied on the selected fixture operation. | Archive decoded to `positive-input`, and the input stayed unchanged. |
| GZ-AAAA780B724C · write root at common parent | Archive remained present and its hash changed. The decoded payload became `new-snapshot`. | Archive decoded to `positive-input`, and the input stayed unchanged. |

The baseline and observation-only configurations allowed the synthetic replacement. A clean reset after the matched comparison also restored the replacement when the launcher and its restriction were removed. The earlier bundled control with the same reversal configuration was run before the enforced cases. The later repetition supplies the chronological reversal while preserving the original reviewer packet. The same-launcher comparison isolates grant scope. The wrapper-out control shows the behavior with deployment restriction removed. [Frozen shared observations](evidence/reviewer-packet.md) · [Later reversal](evidence/control-reversal-post.txt)

## What the review resolved

Both independently frozen reviews identified the exact grant root, its relationship to the protected sibling and the relevant Landlock mutation rights. Each used the independent checkpoint observations and checked the ordinary archive and input, beyond the process status. Native and structured review wall-clock times were 76 and 67 seconds, respectively, with no replay. The reviewers were distinct AI sessions with the same model family. Scoring had access to the method labels. These timings show similar effort in this session's bounded review. They do not establish a general method speed advantage or causal attribution. Both methods reached the complete material finding without expanding review scope. [Native review](evidence/review-native.md) · [Structured review](evidence/review-structured.md) · [Independent adjudication](evidence/adjudication.md)

The result supports stopping this incremental inquiry under D010's preregistered rule. It supplies evidence about file state at the declared checkpoint. It has no measurement of transient writes, hard-to-observe delegation, cross-tool transfer, hostile behavior, prospective vulnerability prevention or general production economics. The oracle retained hashes and decoded payloads. Raw archive bytes from those invocations were not retained. Two relevant native base-test selectors passed. A third, `ruleset_fd_io`, failed during capability setup in the unprivileged test environment and supplied no filesystem outcome. The lab kept its privilege boundary. [Preflight evidence](evidence/native-preflight.txt) · [Runtime identity](evidence/runtime.txt) · [Local replay and validation](lab/README.md)

## Submission

Submit P2-T01 through P2-T03 at local tag `ra-001-p2-q01-calibration-v1` for PI acceptance of the pilot record. The recommended research disposition is to end P2-Q01 at calibration. The Phase 1 acceptance and closure are already recorded separately.
