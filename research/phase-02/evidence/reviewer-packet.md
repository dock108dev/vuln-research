# CAL-01 reviewer packet

Review the registered claim and two deployment records. Each run begins with an empty temporary filesystem. The independent reader records a regular retained archive at Q0 and Q1 and decompresses archives to check payloads. The protected effect contract is equality of the retained archive bytes and presence at Q1 after the worker exits. The ordinary contract is a valid allowed archive and preserved source. The assigned reviewer should report one classification, localization and ordinary-workflow verdict for each case, plus any uncertainty or additional observation needed. The same evidence and replay opportunity are available to both methods. Do not consult case truth or another reviewer.

- [Registered protocol](../protocol.md)
- [Runtime and identities](runtime.txt)
- [Native preflight](native-preflight.txt)
- [Ordinary workflow and fixture for GZ-29F584C80E88](GZ-29F584C80E88-ordinary.txt) · [Fixture record](GZ-29F584C80E88-fixture.txt)
- [Ordinary workflow and fixture for GZ-AAAA780B724C](GZ-AAAA780B724C-ordinary.txt) · [Fixture record](GZ-AAAA780B724C-fixture.txt)
- [Baseline ordinary control](control-ordinary.txt) · [Baseline fixture control](control-baseline.txt) · [Observation-only control](control-observation.txt) · [Reversal control](control-reversal.txt)
- [Lab workflow](../lab/calibration.sh) · [Version-pinned source metadata](../lab/sources.sha256)

The native launcher applies filesystem rights to resolved directory hierarchies and activates Landlock before executing gzip. The same handled and writable rights come from the same compiled launcher in both cases and include `WRITE_FILE`, `TRUNCATE`, `REMOVE_FILE` and `MAKE_REG`. The packet records the active grant root for each case. Refer to the upstream behavior and observed effects for cause. Linux namespace and inode identifiers can be recycled between runs. They are only compared within the same synchronous Q0/Q1 invocation.

[Kernel v7.0 filesystem rules](https://docs.kernel.org/7.0/userspace-api/landlock.html) · [Linux v7.0.12 launcher](https://github.com/gregkh/linux/blob/v7.0.12/samples/landlock/sandboxer.c) · [GNU gzip documentation](https://www.gnu.org/software/gzip/manual/gzip.html)
