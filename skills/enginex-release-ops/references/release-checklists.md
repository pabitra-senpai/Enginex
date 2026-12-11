# Release Checklists

## Contents

1. Pre-release checklist (all platforms)
2. Web and backend release
3. Android release
4. iOS release
5. Browser extension release
6. Bot release
7. Post-release verification
8. Release notes template

Always confirm store and host requirements against the current official documentation, because policies, required API levels, review rules, and limits change.

## 1. Pre-release checklist (all platforms)

- [ ] Clean checkout builds and tests pass using the documented commands.
- [ ] Dependencies audited. No unaddressed critical vulnerability.
- [ ] No secrets, test credentials, or debug endpoints in the artifact.
- [ ] Debug logging and developer tools disabled for release.
- [ ] Version number bumped. Changelog updated.
- [ ] Data migration tested from the previous released version.
- [ ] Backward compatibility with older clients and stored data confirmed.
- [ ] Privacy-relevant changes reviewed: data collected, permissions, third-party SDKs.
- [ ] Rollback plan written.
- [ ] Smoke test list prepared.

## 2. Web and backend release

- [ ] Production environment variables set and validated at startup (fail fast on missing config).
- [ ] Build output type matches the host (static export, server, edge). Host limits checked: function duration, memory, payload size, cold starts, free-tier sleep behavior.
- [ ] Database migrations applied in the right order relative to code deploy.
- [ ] Health check endpoint responds.
- [ ] Security headers, HTTPS, and cross-origin policy reviewed.
- [ ] Caching headers correct for static and dynamic content.
- [ ] Error pages and monitoring configured.

## 3. Android release

- [ ] Release build type with code shrinking and resource optimization enabled and tested. Keep rules verified so reflection and serialization still work.
- [ ] Signing configured with a protected keystore that is backed up outside the repository. Losing the upload key causes serious trouble.
- [ ] `versionCode` increased and `versionName` updated.
- [ ] Target and minimum SDK meet the store's current requirements.
- [ ] Permissions in the manifest are minimal and justified. Privacy policy and data safety declarations match behavior.
- [ ] Tested on at least one low-end device and one recent device, various screen sizes, dark mode, and large font.
- [ ] Release artifact tested, not just the debug build.

## 4. iOS release

- [ ] Version and build number updated.
- [ ] Signing, provisioning, and capabilities correct.
- [ ] Privacy manifest, usage description strings, and data declarations accurate for the SDKs included.
- [ ] Tested on supported OS versions and device classes.
- [ ] Review guideline compliance checked for the features included.

## 5. Browser extension release

- [ ] `manifest.json` version incremented.
- [ ] Permissions and host permissions minimal. Each justified in the store listing.
- [ ] No remotely hosted executable code. All logic is packaged.
- [ ] Tested in a clean browser profile.
- [ ] Package contains only needed files. No source maps or secrets.
- [ ] Store listing, privacy disclosures, and screenshots accurate.

## 6. Bot release

- [ ] Token and secrets loaded from environment, never committed.
- [ ] Transport chosen deliberately (webhook or polling) and not running twice against the same token.
- [ ] Webhook secret verification enabled.
- [ ] Handles restarts: persisted state, resumable jobs, no duplicate processing after redeploy.
- [ ] Rate limit handling and flood protection in place.
- [ ] Hosting free-tier behavior understood (sleep, restarts, ephemeral disk) and the design tolerates it.

## 7. Post-release verification

- [ ] Smoke test core user journeys on the deployed artifact.
- [ ] Error rate, latency, crash rate compared to baseline for the first period after release.
- [ ] Logs show the expected version.
- [ ] Be ready to roll back if the agreed signal is hit.

## 8. Release notes template

```
## <version> - <date>

### Added
- <user-visible feature>

### Changed
- <behavior change, with any action required>

### Fixed
- <bug, in user terms>

### Security
- <fix or hardening, without exploit detail>

### Upgrade notes
- <migrations, config changes, breaking changes, deprecations>
```
