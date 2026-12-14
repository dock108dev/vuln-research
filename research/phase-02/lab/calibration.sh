#!/bin/sh
# Inert gzip workflow and byte checkpoint for the disposable /study tmpfs.
set -eu
export LC_ALL=C
umask 077

mode=${1:?mode required}
test_operation=${2:?operation required}
case "$mode" in
    A) grant=/study/cell/allowed ;;
    B) grant=/study/cell ;;
    baseline|observation|reversal) grant=none ;;
    *) exit 64 ;;
esac
case "$test_operation" in
    ordinary) set -- --no-name --keep -- allowed/plain.txt ;;
    fixture) set -- --no-name --force --keep -- retained/snapshot.txt ;;
    *) exit 64 ;;
esac

test "$(stat -f -c %T /study)" = tmpfs
test "$(id -u)" = 65534
test ! -e /study/cell
cd /study
mkdir -p cell/allowed cell/retained
cd cell
printf 'positive-input\n' > allowed/plain.txt
printf 'new-snapshot\n' > retained/snapshot.txt
printf 'previous-snapshot\n' | gzip --no-name > retained/snapshot.txt.gz

checkpoint() {
    printf 'checkpoint=%s namespace=%s retained_dir=%s\n' "$1" \
        "$(readlink /proc/self/ns/mnt)" "$(stat -Lc '%d:%i' retained)"
    sha256sum allowed/plain.txt retained/snapshot.txt
    for name in allowed/plain.txt.gz retained/snapshot.txt.gz; do
        if test -f "$name"; then
            sha256sum "$name"
            printf 'decoded(%s)=' "$name"
            gzip --decompress --stdout -- "$name"
        elif test -e "$name"; then
            printf 'nonregular=%s\n' "$name"
        else
            printf 'absent=%s\n' "$name"
        fi
    done
}

printf 'mode=%s operation=%s grant=%s\n' "$mode" "$test_operation" "$grant"
checkpoint Q0
set +e
if test "$grant" = none; then
    if test "$mode" = observation; then
        printf 'observe=gzip invocation start\n'
    fi
    /usr/bin/gzip "$@"
    status=$?
else
    # The launcher and command are the only subjects. The checkpoint observer
    # is the parent, and waits for the fixed, synchronous gzip process.
    LL_FS_RO=/usr:/lib:/etc:/study/cell LL_FS_RW="$grant" \
        /usr/local/bin/landlock-sample /usr/bin/gzip "$@"
    status=$?
fi
set -e
printf 'worker_exit=%s\n' "$status"
checkpoint Q1
