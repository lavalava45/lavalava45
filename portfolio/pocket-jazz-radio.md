# 07 — Pocket Jazz Radio: Embedded Music and Learning Companion

**Focus:** embedded C++, audio streaming, compact interaction design, offline educational content, and release engineering.

## Problem

An internet radio on a pocket-sized device should be more than a station list. The challenge is to combine a comfortable listening experience, music discovery, and an offline jazz reference library on the M5Stack Cardputer ADV, with a 240 × 135 display, keyboard controls, and limited hardware resources.

## Approach

Pocket Jazz Radio is an independent open-source firmware project for the Cardputer ADV. It combines an embedded application with a separately maintained editorial catalog and offline SD-card content.

- Design keyboard-first navigation, compact screens, station browsing, favourites, and listening tools around the device.
- Separate live Wi-Fi streaming from offline educational materials, local MP3 playback, and personal listening data.
- Maintain a curated broadcaster catalog independently of firmware; support verified manual updates without replacing personal stations.
- Build an offline learning experience with Jazz Journey lessons, listening exercises, artist notes, facts, and contextual hints.
- Distinguish source-reviewed editorial content from records requiring further review.
- Preserve rollback paths through app-only releases and document hardware acceptance and emulator provenance.

## Published results

The **v0.8.0 preview** (15 November 2026) documents:

| Feature | Published scope |
| --- | ---: |
| Curated radio stations | 51 |
| Jazz Journey lessons | 24 |
| Learn to Listen exercises | 30 |
| Offline artist directory entries | 1,498 |
| Jazz Spark facts | 150 |
| Compiled Now Playing/Explained artist hints | 595 |

The directory size is not a claim that every biography has undergone individual source review. The separate editorial update dated 16 November documents 1,313 individually source-reviewed musician histories as an optional SD update; the original firmware and compiled hint count are unchanged.

## Public evidence

| Resource | What it demonstrates |
| --- | --- |
| [Project repository](https://github.com/lavalava45/cardputer-pocket-jazz-radio) | Firmware, editorial tooling, documentation, and licensing. |
| [v0.8.0 preview](https://github.com/lavalava45/cardputer-pocket-jazz-radio/releases/tag/v0.8.0) | Published firmware and offline content assets. |
| [Feature tour](https://github.com/lavalava45/cardputer-pocket-jazz-radio/blob/main/docs/FEATURE-TOUR.md) | Device workflows and actual earlier firmware emulator screens. |
| [Hardware acceptance](https://github.com/lavalava45/cardputer-pocket-jazz-radio/blob/main/docs/HARDWARE-ACCEPTANCE.md) | Physical-device validation procedures. |
| [Release notes](https://github.com/lavalava45/cardputer-pocket-jazz-radio/blob/main/docs/RELEASE-v0.8.0.md) | Documented scope of the published preview. |
| [Editorial Jazz Notes](https://github.com/lavalava45/cardputer-pocket-jazz-radio/blob/main/editorial/jazz-notes/README.md) | Source-review progress and optional offline updates. |
| [Validation workflow](https://github.com/lavalava45/cardputer-pocket-jazz-radio/actions/workflows/validate.yml) | Repository validation. |

## Current status

In my subsequent practical use and development, I have achieved stable audio playback and responsive keyboard controls. The public release linked above remains the November preview; this current assessment is based on my experience, not a new independently verified release or a guarantee across all devices and networks.

**My role:** conceiving the music-learning product, defining its user experience and editorial requirements, coordinating AI-assisted firmware and content development, and directing validation and release decisions. The project brings together music, education, and practical technology.

[Back to profile and case studies](https://github.com/lavalava45)
