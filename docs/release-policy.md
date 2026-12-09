# Release compatibility

This component's declared release line is **0.2**. Owner CI checks
the tracked version policy on pull requests, main updates and tag pushes.
Patch versions advance independently and preserve the accepted package contract.

Use the immutable version tag to identify a release and the whole-artifact digest
to verify the published bytes. See [Releasing](releasing.md) for this repository's
publication channels.

Spanopticon consumes published component artifacts in its own [release and
qualification flow](https://github.com/hyperme-sh/spanopticon/blob/main/docs/releases.md).

## Artifact qualification

Package CI verifies the Python runtime and packaged protocol resource against the source, then exercises the descriptor and message round trips using the installed wheel and the wheel rebuilt from the source distribution.

The archived release record preserves the original source revision and published asset digests. [Historical provenance](https://github.com/hyperme-sh/controlplane-proto/blob/7e0cce6ff6ffc773b102bc15baf92f48d5d59986/releases/accepted/provenance.json)
