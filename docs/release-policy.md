# Release compatibility

This component's declared release line is **0.2**. Owner CI checks
the tracked version policy on pull requests, main updates and tag pushes.
Patch versions advance independently and preserve the accepted package contract.

Keep any candidate metadata, the qualified artifact and its exported contract
tied to the owner build. Preserve immutable published artifacts and record
stable provenance in `releases/accepted`. See [Releasing](releasing.md) for
this repository's current publication channels.

Spanopticon consumes published component artifacts in its own [release and
qualification flow](https://github.com/hyperme-sh/spanopticon/blob/main/docs/releases.md).

## Artifact-backed baseline and candidate

`releases/accepted` records the `0.24.0` protocol wheel for tag `v0.24.0`.
`provenance.json` binds that record to the source revision, the GitHub release
id, and the published asset digests. It is the component baseline for this
package.

A candidate names the built wheel with a content-addressed `urn:sha256:` URI.
Package CI rebuilds the wheel and rejects any mismatch in its version, digest,
or exported contract before retaining publishable bytes. Stable publication
also requires automated release admission. The downloadable release URL is
supplied when that publication runs. Channel behavior for Actions artifacts,
`test-<commit>` snapshots, and the `v0.24.0` release is documented in
[releasing.md](releasing.md). Automatic package prereleases are not published.
