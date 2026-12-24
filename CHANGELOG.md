# Changelog

## [0.10.11a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.11a1) (2026-12-24)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.10a1...0.10.11a1)

**Merged pull requests:**

- fix: store received audio in a temporary file, log denials, transform once [\#86](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/86) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.10a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.10a1) (2026-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.9a1...0.10.10a1)

**Merged pull requests:**

- fix: treat an empty audio of speak:b64\_audio.response as a failure [\#84](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/84) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.9a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.9a1) (2026-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.8a1...0.10.9a1)

**Merged pull requests:**

- fix: do not decode a null audio of speak:b64\_audio.response [\#82](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/82) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.8a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.8a1) (2026-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.7a1...0.10.8a1)

**Merged pull requests:**

- fix: treat a socket error during a send as a lost link [\#80](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/80) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.7a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.7a1) (2026-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.6a2...0.10.7a1)

**Merged pull requests:**

- fix: a link outage does not end the microphone loop [\#78](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/78) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.6a2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.6a2) (2026-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.6a1...0.10.6a2)

**Merged pull requests:**

- test: the relay order test can fail [\#76](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/76) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.6a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.6a1) (2026-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.5a1...0.10.6a1)

**Merged pull requests:**

- fix: send the site of --siteid to the server [\#74](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/74) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.5a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.5a1) (2026-12-22)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.4a2...0.10.5a1)

**Merged pull requests:**

- fix: name the satellite identity in the set-identity command [\#69](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/69) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.4a2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.4a2) (2026-12-22)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.4a1...0.10.4a2)

**Merged pull requests:**

- chore: require Python 3.11 or later [\#68](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/68) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.4a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.4a1) (2026-11-13)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.3a1...0.10.4a1)

**Merged pull requests:**

- fix\(ci\): set test\_path so the build test actually runs the tests [\#65](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/65) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.3a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.3a1) (2026-09-19)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.2a1...0.10.3a1)

**Merged pull requests:**

- fix: the satellite keeps its own HiveMind identity \(CRYPTO-1 §2\) [\#63](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/63) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.2a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.2a1) (2026-09-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.1a1...0.10.2a1)

**Merged pull requests:**

- fix: send sample\_rate and sample\_width with RAW\_AUDIO frames [\#61](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/61) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.10.1a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.1a1) (2026-09-01)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.0a4...0.10.1a1)

**Merged pull requests:**

- fix\(deps\): raise floor pins to proven HiveMind stack [\#59](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/59) ([JarbasAl](https://github.com/JarbasAl))

## [0.10.0a4](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.0a4) (2026-08-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.0a3...0.10.0a4)

**Merged pull requests:**

- docs: add AGENTS.md with per-repo agent conventions [\#57](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/57) ([JarbasAl](https://github.com/JarbasAl))

## [0.10.0a3](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.0a3) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.0a2...0.10.0a3)

**Merged pull requests:**

- docs: correct claims that no longer match the code [\#55](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/55) ([JarbasAl](https://github.com/JarbasAl))

## [0.10.0a2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.0a2) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.10.0a1...0.10.0a2)

**Merged pull requests:**

- chore\(ci\): drop the broken, redundant Dependabot config [\#53](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/53) ([JarbasAl](https://github.com/JarbasAl))

## [0.10.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.10.0a1) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.9.0a3...0.10.0a1)

**Merged pull requests:**

- feat: client-side audio and tts transformer pipelines [\#47](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/47) ([JarbasAl](https://github.com/JarbasAl))

## [0.9.0a3](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.9.0a3) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.9.0a2...0.9.0a3)

**Merged pull requests:**

- docs: drop misleading listener terminology [\#50](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/50) ([JarbasAl](https://github.com/JarbasAl))

## [0.9.0a2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.9.0a2) (2026-07-31)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.9.0a1...0.9.0a2)

**Merged pull requests:**

- docs: rewrite README in Simplified Technical English [\#48](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/48) ([JarbasAl](https://github.com/JarbasAl))

## [0.9.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.9.0a1) (2026-06-25)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.8.0a4...0.9.0a1)

**Merged pull requests:**

- feat: modernize deps to bus-client 2.x, full CI suite, e2e + docs [\#45](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/45) ([JarbasAl](https://github.com/JarbasAl))

## [0.8.0a4](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.8.0a4) (2026-06-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.8.0a3...0.8.0a4)

**Merged pull requests:**

- test\(e2e\): refresh hivescope pin 0.3.0a1→0.5.0a2; move policy pins into pyproject [\#42](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/42) ([JarbasAl](https://github.com/JarbasAl))

## [0.8.0a3](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.8.0a3) (2026-06-05)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.8.0a2...0.8.0a3)

**Merged pull requests:**

- Update dependency hivescope to v0.3.0a3 [\#38](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/38) ([renovate[bot]](https://github.com/apps/renovate))

## [0.8.0a2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.8.0a2) (2026-06-05)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.8.0a1...0.8.0a2)

**Merged pull requests:**

- docs: hive-owned STT/TTS + homelab-vs-service scaling note [\#39](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/39) ([JarbasAl](https://github.com/JarbasAl))

## [0.8.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.8.0a1) (2026-06-05)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.3a3...0.8.0a1)

**Merged pull requests:**

- feat: modernize deps + ACL policy e2e tests [\#36](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/36) ([JarbasAl](https://github.com/JarbasAl))

## [0.7.3a3](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.3a3) (2026-02-02)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.3a2...0.7.3a3)

**Merged pull requests:**

- chore\(deps\): update actions/checkout action to v6 [\#20](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/20) ([renovate[bot]](https://github.com/apps/renovate))

## [0.7.3a2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.3a2) (2026-01-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.3a1...0.7.3a2)

**Merged pull requests:**

- chore\(deps\): update dependency ovos-audio to \<1.1.2 [\#32](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/32) ([renovate[bot]](https://github.com/apps/renovate))

## [0.7.3a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.3a1) (2026-01-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.2a5...0.7.3a1)

**Merged pull requests:**

- fix: ensure unique session\_id [\#29](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/29) ([JarbasAl](https://github.com/JarbasAl))

## [0.7.2a5](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.2a5) (2026-01-09)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.2a4...0.7.2a5)

**Merged pull requests:**

- chore\(deps\): update dependency ovos-plugin-manager to \<2.1.2 [\#27](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/27) ([renovate[bot]](https://github.com/apps/renovate))

## [0.7.2a4](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.2a4) (2025-12-19)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.2a3...0.7.2a4)

**Merged pull requests:**

- chore\(deps\): update dependency ovos-plugin-manager to v2 [\#25](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/25) ([renovate[bot]](https://github.com/apps/renovate))

## [0.7.2a3](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.2a3) (2025-12-19)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.2a2...0.7.2a3)

## [0.7.2a2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.2a2) (2025-12-19)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.2a1...0.7.2a2)

**Merged pull requests:**

- chore\(deps\): update dependency ovos-audio to v1 [\#23](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/23) ([renovate[bot]](https://github.com/apps/renovate))
- chore\(deps\): update actions/setup-python action to v6 [\#22](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/22) ([renovate[bot]](https://github.com/apps/renovate))

## [0.7.2a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.2a1) (2025-12-18)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.1...0.7.2a1)

**Merged pull requests:**

- chore: Configure Renovate [\#17](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/17) ([renovate[bot]](https://github.com/apps/renovate))

## [0.7.1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.1) (2025-07-02)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.1a1...0.7.1)

**Merged pull requests:**

- Release 0.7.1a1 [\#16](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/16) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.7.1a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.1a1) (2025-07-02)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.0...0.7.1a1)

**Merged pull requests:**

- Including voice files in pypi distribution. [\#15](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/15) ([ser](https://github.com/ser))

## [0.7.0](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.0) (2024-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.0a2...0.7.0)

**Merged pull requests:**

- Release 0.7.0a2 [\#14](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/14) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.7.0a2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.0a2) (2024-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.7.0a1...0.7.0a2)

**Merged pull requests:**

- performance: speed up b64 operations [\#13](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/13) ([JarbasAl](https://github.com/JarbasAl))

## [0.7.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.7.0a1) (2024-12-21)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.6.0...0.7.0a1)

**Merged pull requests:**

- Release 0.7.0a1 [\#12](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/12) ([github-actions[bot]](https://github.com/apps/github-actions))
- feat: cli interface [\#11](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/11) ([JarbasAl](https://github.com/JarbasAl))

## [0.6.0](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.6.0) (2024-10-30)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.6.0a1...0.6.0)

**Merged pull requests:**

- Release 0.6.0a1 [\#10](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/10) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.6.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.6.0a1) (2024-10-30)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.5.0...0.6.0a1)

**Merged pull requests:**

- feat:media [\#9](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/9) ([JarbasAl](https://github.com/JarbasAl))

## [0.5.0](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.5.0) (2024-10-30)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.5.0a1...0.5.0)

**Merged pull requests:**

- Release 0.5.0a1 [\#8](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/8) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.5.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.5.0a1) (2024-10-30)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.4.0...0.5.0a1)

**Merged pull requests:**

- feat:playback thread [\#7](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/7) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.0](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.4.0) (2024-10-30)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.4.0a1...0.4.0)

**Merged pull requests:**

- Release 0.4.0a1 [\#6](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/6) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.4.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.4.0a1) (2024-10-30)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.3.0...0.4.0a1)

**Merged pull requests:**

- feat:binary handlers [\#5](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/5) ([JarbasAl](https://github.com/JarbasAl))

## [0.3.0](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.3.0) (2024-10-30)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.3.0a1...0.3.0)

**Merged pull requests:**

- Release 0.3.0a1 [\#4](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/4) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.3.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.3.0a1) (2024-10-26)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.2.0...0.3.0a1)

**Merged pull requests:**

- feat:phal [\#3](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/3) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.0](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.2.0) (2024-10-25)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/0.2.0a1...0.2.0)

**Merged pull requests:**

- Release 0.2.0a1 [\#2](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/2) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.0a1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/tree/0.2.0a1) (2024-10-25)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-mic-satellite/compare/fb82358fa1493c32676647a2ace2420bc6aa4986...0.2.0a1)

**Merged pull requests:**

- feat:semver [\#1](https://github.com/JarbasHiveMind/hivemind-mic-satellite/pull/1) ([JarbasAl](https://github.com/JarbasAl))



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
