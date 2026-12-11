---
title: GT7 Suspension Tuning & Codebase Wiki — Index
type: index
tags: [index, gt7, wiki]
updated: 2026-12-11
patch_era: v1.73-spec-iv-p2
source_count: 2
status: active
---

# Wiki Index

สารบัญหลักของคลังความรู้ **GT7 Suspension Tuning & Codebase Wiki** — อัปเดตอัตโนมัติทุกครั้งที่มีการ ingest หรือสร้างหน้าใหม่

- [[overview|Overview — ภาพรวมฟิสิกส์ GT7 และโครงสร้างโค้ด]]
- [[log|Log — ประวัติการทำงานของวิกิ]]

## Sources (`wiki/sources/`)
- [[project-dev-history|Project Development History (2026-10 to 2026-11)]] — สรุปจาก 100 commits และ 13 แผนพัฒนา
- [[skill-md-physics-baseline|SKILL.md Physics Baseline (v1.72+ Spec IV)]] — สรุปฐานความรู้ฟิสิกส์ GT7 จาก `SKILL.md`

## Patches & Timelines (`wiki/patches/`)
- [[project-release-timeline|Project Release & Progress Timeline (v0.1.0 → v0.2.0)]] — ไทม์ไลน์ความคืบหน้าโปรเจกต์
- [[gt7-physics-eras|GT7 Physics Eras (Pre-v1.49 → v1.73+ Spec IV Part 2)]] — ยุคฟิสิกส์ GT7 และกฎคัดกรองค่าจูน

## Codebase (`wiki/code/`)
- [[architecture-overview|Architecture Overview — GT7 Suspension Tuner]] — ภาพรวมระบบทั้ง 4 ชั้นและ CI/CD
- [[physics-solver-core|Physics & Solver Core (lib/ + setup*.py)]] — แกนคำนวณช่วงล่างและพลศาสตร์รถยนต์
- [[database-and-catalog|Database, Builder & Catalog (db/ + scripts/)]] — ฐานข้อมูล 590 รถ / 123 สนาม และระบบ Catalog
- [[desktop-gui|Desktop GUI (PyQt6 — gui/)]] — แอปเดสก์ท็อป Dark-Cockpit และระบบ Brand Central / World Circuits

## Concepts (`wiki/concepts/`)
- [[gt7-80-20-modeling-stance|GT7 80% Sim / 20% Arcade Modeling Stance]] — หลักการโมเดลฟิสิกส์ให้ตรงเกมจริง
- [[trail-braking-and-brake-bias|Trail-Braking, Brake Bias Polarity & Drivetrain Matrix]] — ขั้วเบรกและตารางจูนตามระบบขับเคลื่อน
- [[controller-vs-wheel-171|Controller (DualSense) vs Wheel Dynamics (GT7 1.71+)]] — ความต่างระหว่างจอยกับพวงมาลัย
- [[kangarooing-and-surface-grip|Kangarooing Simulator & Surface Grip Profiles]] — การจำลองอาการเด้งและผิวสนาม

## Cars (`wiki/cars/`)
_ยังไม่มีหน้ารถ — รอดึงประวัติแชตจูนรถจริงจาก Antigravity ในรอบถัดไป_

## Circuits (`wiki/circuits/`)
- [[autumn-ring|Autumn Ring (5 Layouts / 10 Configs — Update 1.73)]] — สนามคลาสสิกและส่วนขยาย 8.723 กม. พร้อมแนวทางจูน 2 ระบอบ (25 m Classic vs 66 m+ East/West/GP)

## Comparisons (`wiki/comparisons/`)
_ยังไม่มีหน้าเปรียบเทียบ_

## Open Questions (`wiki/questions/`)
_ยังไม่มีคำถามปลายเปิด_
