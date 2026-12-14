# Calibration replay

The reviewer-independent [registered protocol](../protocol.md) defines the cases, controls, admissibility and early stop. `calibration.sh` uses ordinary gzip operations on original bytes created on an empty tmpfs. The outer observer records file state before launch and after the worker exits. Separate disposable instances keep the positive and protected operations independent.

Build inputs were the existing Ubuntu 24.04 Docker image by digest, Ubuntu package versions recorded in the runtime evidence, and public Linux stable tag `v7.0.12`. The [runtime manifest](../evidence/runtime.txt) records the resulting artifacts and version identities. Build recipe and source SHA-256 list are retained here for replay. Retaining exact identities is independent of whether another build produces bit-identical binaries.

The Docker arguments used for the calibration kept the root filesystem read-only, network disabled, Linux capabilities dropped, and privilege elevation disabled. The script entered through stdin. Case bodies and output remained in ephemeral memory filesystems and logs. No host paths were mounted. The version-pinned Landlock base tests were launched with the same unprivileged execution conditions.

## Reproduce the recorded environment

Use a disposable build directory. For each path in [sources.sha256](sources.sha256), fetch it from the upstream `gregkh/linux` repository at tag `v7.0.12`. The upstream paths map as follows.

| Local path | Upstream path |
|---|---|
| `sandboxer.c` | `samples/landlock/sandboxer.c` |
| `include/linux/*.h` | `include/uapi/linux/*.h` |
| `selftests/…` | `tools/testing/selftests/…` |

Verify those inputs against the list before compilation. Build `Dockerfile.toolchain` as `ra001-pilot-toolchain:local`, then `Dockerfile.native` as `ra001-pilot-native:local` in that same build context. The toolchain package mirror can change. Use the retained image ID for exact replay on the original host, or record and compare the rebuilt package and executable identities. The downloaded filesystem self-test source was inspected for applicability. The native image compiles the base self-test. A setup check that needs capabilities is outside this environment.

Example replay of an ordinary authorized workflow, with the same runtime isolation.

```sh
docker run --rm -i --network none --read-only --cap-drop ALL \
  --security-opt no-new-privileges --user 65534:65534 \
  --tmpfs /study:rw,nosuid,nodev,noexec,mode=1777 \
  ra001-pilot-native:local /bin/sh -s -- A ordinary \
  < research/phase-02/lab/calibration.sh
```

The first argument selects the case configuration or control shown in its transcript. The second selects the normal archive or the harmless retained-archive fixture workload. A launch record and valid Q0/Q1 observations are required to interpret the result. Separate Docker invocations give each workload a fresh tmpfs.

Recheck the frozen shared evidence locally with `shasum -a 256 -c research/phase-02/evidence/shared-packet.sha256`. Compare each Q0/Q1 record with `python3 research/phase-02/lab/verify-records.py`.
