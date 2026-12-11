---
title: "GT7 Physics Eras (Pre-v1.49 → v1.73+ Spec IV Part 2)"
type: patch
tags: [patch, physics, timeline, gt7]
updated: 2026-12-11
patch_era: v1.73-spec-iv-p2
source_count: 2
status: active
---

# GT7 Physics Eras (`Pre-v1.49` → `v1.73+ Spec IV Part 2`)

ตารางอ้างอิงยุคฟิสิกส์ของ Gran Turismo 7 สำหรับคัดกรองข้อมูลและค่าจูนจากชุมชนออนไลน์ (อ้างอิง [[skill-md-physics-baseline]])

| ช่วงเวลา | ยุคแพตช์ | สถานะฟิสิกส์สำคัญ | กฎการใช้งานในวิกิ |
| :--- | :--- | :--- | :--- |
| **ก่อน 25 ก.ค. 2024** | **Pre-v1.49** (`v1.00–v1.48`) | ไม่มี bump stop, โหลดเตี้ยติดพื้นได้, สปริงรถบ้านแข็ง `3.5–4.5 Hz` | **ห้ามใช้ (Obsolete)** — ทำให้รถเด้ง, ล้อติดซุ้ม, และหน้าดื้อรุนแรงในแพตช์ปัจจุบัน |
| **25 ก.ค. 2024 – 19 ส.ค. 2026** | **v1.49 – v1.70** | เพิ่มระบบ bump stop, การยุบตัวแก้มยาง และการชนซุ้มล้อ (fender clipping) | **ต้องตรวจทาน (Transitional)** — ระวังคำแนะนำเก่าเรื่อง Steering Angle Adapter หรือ LSD Braking ต่ำเกินไปสำหรับจอย |
| **20 ส.ค. 2026 – 14 ต.ค. 2026** | **v1.71** | ปรับเส้นโค้งสลิปยางใหม่, แยก Ackermann steering รายคัน, ปรับการทำงานโช้ค | **ใช้ได้ (Core Physics)** — เป็นฐานฟิสิกส์หลักของจอย/พวงมาลัยและระบบเบรกใน [[trail-braking-and-brake-bias]] และ [[controller-vs-wheel-171]] |
| **15 ต.ค. 2026 – 9 ธ.ค. 2026** | **v1.72 (Spec IV)** | คงฟิสิกส์ยาง/เลี้ยวของ `v1.71`, ปรับค่าเริ่มต้นช่วงล่างและ LSD ของรถ Gr.1–Gr.4 และจำกัดบัลลาสต์รถเบา | **ใช้ได้ (Current Physics Base)** — เป็นมาตรฐานหลักของทั้ง `SKILL.md` และ [[physics-solver-core]] |
| **10 ธ.ค. 2026 – ปัจจุบัน** | **v1.73 (Spec IV Part 2)** | **อัปเดตเน้นคอนเทนต์ (Content-heavy):** เพิ่มรถ 7 คัน, สนาม [[autumn-ring]] (5 เลย์เอาต์ / 10 รูปแบบรวม Reverse), Engine Swaps 10 รายการ, GT Sophy 3.0 (ฝน + ออกตัวกริด), และ Fanatec ITM; **ปรับฟิสิกส์เฉพาะจุดเล็กน้อย** (เส้นแรงบิด EV ของ Hyundai IONIQ 6 N '25, ค่าช่วงล่างเริ่มต้น Suzuki Jimny Sierra JC/XC '18, การควบคุมจอย DualSense บนทางฝุ่น, และปลดล็อกยาง Dirt/Snow ให้ Porsche 911 Carrera RS '73) — **ไม่มีการเปลี่ยนแปลงคณิตศาสตร์โซลเวอร์หลักของ `v1.71`/`v1.72`** | **ยุคปัจจุบัน (Current)** — คงค่าจูนและสมการช่วงล่าง `v1.71`/`v1.72` ใน [[physics-solver-core]] ไว้ตามเดิม ไม่ต้อง recalibrate โซลเวอร์ |
