# Holy

The live version changes most of the Holy tree. Oath of Light, Boundless Light and the new Holy Power give the Paladin its single-target healing. The design goal of Holy is the best healer on one tank. The hotfixes of 15 December 2026 give Holy a large increase (estimate, Analysis, Healing, part 12). At a 175% critical heal, the live Paladin is now 19–25% above the Druid on one tank (W14). In raids, it is 8–11% below the Druid.

The same hotfixes decrease the mana cost of Light's Vigil by 20%. This is a part of Light's Vigil (C-H7), thus the live version adopts C-H7 in part. Holy now has two proposals: a stronger dispel on Purifying Power (C-H10) and the new talent Sealed Strike (C-H11). The spell changes (C2, C4, C5) also apply to Holy.

- A stronger dispel: Cleanse and Purify remove one more effect, in place of a small mana cost decrease (Purifying Power, C-H10).
- A use for Holy Strike and the Seals in a healer build (Sealed Strike, C-H11). Seal of Light gives a party heal, Seal of Wisdom gives mana, and the damage Seals give a Holy hit.

## Hotfixes of 15 December 2026

Blizzard published the changes on 12 December 2026 (Sources). They go live with the weekly maintenance of 15 December. wowsims does not have them yet, thus all values in this tab are model estimates.

| Change | Before | After |
| --- | --- | --- |
| Holy Shock base healing | 384 (rank 4) | +100%. The model uses 768. If the base is 640, the raid values are about 4 points lower |
| Oath of Light | Holy Light +600, Flash of Light +175, Holy Shock +345, mana cost | Holy Light +600, Flash of Light +350, Holy Shock +600, no mana cost |
| Infusion of Light | Charges | No charges. Holy Light is 1 sec faster for the full 15 sec |
| Illumination | 50% of the base mana cost | 70% |
| Light's Vigil | 730 / 1,000 / 1,340 mana | 20% less: 584 / 800 / 1,072 mana |

**Healing model, against the Druid, 715 healing power, 175%, 3 / 5 / 10 min**

| Case | Raid | One tank |
| --- | --- | --- |
| Hotfixes of 4 December | −43% / −40% / −42% | −5% / −3% / −10% |
| **Hotfixes of 15 December** | **−11% / −8% / −11%** | **+19% / +25% / +25%** |
| Hotfixes of 15 December, 900 healing power | −12% / −9% / −12% | +18% / +25% / +24% |
| Hotfixes of 15 December, 225% | +1% / +5% / +2% | +32% / +39% / +38% |

- **One tank.** Oath of Light on Flash of Light gives most of the gain: Flash of Light heals 57% more on the Oath target at 715 healing power. The lead is above the 20% limit of W14 in fights of 5 and 10 min.
- **Lower ranks.** The model uses all ranks of Flash of Light, Holy Light and Holy Shock. Forever decreases the healing power part of a low rank (Analysis, Healing, part 12). Oath of Light adds its full bonus to all ranks (assumption, Open items). In fights of 10 min, the Paladin casts Flash of Light rank 5 and Holy Light rank 1 on the tank to use less mana. This adds 9 points on one tank.
- **Raids.** The raid case is limited by mana. Illumination 70% and the cheaper Light's Vigil give most of the gain. The Paladin is near the Shaman level (0–4% below) and below the Druid and the Priest.
- **After a large hit.** The Paladin heals 34% more than the Druid in 3 sec and 51% more in 6 sec (was 2% more in 3 sec).
- **Other healers.** The Shaman and the Priest also receive more healing on 15 December. The Druid does not change. The model Priest has no Penance, no Power Word: Shield and no Power Infusion, thus its values are too low.

## Holy layout

| Row (points necessary) | Talents | Points in the row |
| --- | --- | --- |
| 1 (0) | Spiritual Focus, Divine Strength | 10 |
| 2 (5) | Healing Light, Reverence, Improved Seals, Purifying Power (C-H10) | 12 |
| 3 (10) | Divine Favor, Illumination, Holy Conduit | 8 |
| 4 (15) | Divine Precision, Infusion of Light, Oath of Light | 5 |
| 5 (20) | Consecrated Ground, Holy Shock, Boundless Light, Sealed Strike (C-H11, new) | 7 |
| 6 (25) | Holy Power | 5 |
| 7 (30) | Light's Vigil | 1 |

- Holy has 48 points (live: 46). Sealed Strike (C-H11) adds 2 ranks in row 5, column 4.
- All other talents keep their places and values of the live trees.

## C-H10. Purifying Power: one more effect (live: a mana cost decrease)

- **Live text.** "Reduces the mana cost of your Cleanse and Purify spells by 10/20% and reduces the cooldown of your Exorcism and Holy Wrath spells by 17/33%." 2 ranks, row 2.
- **Proposed text.** "Your Cleanse and Purify spells have a 50/100% chance to remove 1 additional effect, and the cooldown of your Exorcism and Holy Wrath spells is reduced by 17/33%."
- **Problem.** Cleanse and Purify cost 8% of the base mana (121 mana at level 60). The live talent saves 24 mana for each cast. This is a small value for 2 points, and it does not make the Paladin a better dispeller.
- **Model.** No model talent in another class yet. The talent keeps its live place, its 2 ranks and its Exorcism and Holy Wrath part.
- **Why this talent.** Purifying Power is the dispel talent of Holy. With 2/2, one cast removes 2 effects. The mana for each removed effect is then 61 (live talent: 97), and the time for each effect is half. The Paladin does not need the mana cost decrease after this change.
- **Not modeled.** The healing model has no dispel. The talent gives no healing value.
- **PvP.** One Cleanse removes 2 effects from an ally. Monitor it against classes with many Magic effects.

## C-H11. Sealed Strike (new): Holy Strike with a Seal

- **Live text.** No talent. Row 5 has three talents. In the live version, Holy Strike can trigger Seal of Light, Seal of Wisdom and Seal of Justice with their usual chance. It does not trigger the damage Seals. Sealed Strike does not change this rule.
- **Proposed text.** New talent, 2 ranks, row 5, column 4: "Your Holy Strike gains an effect from your active Seal: Seal of Light: heals all party members for 50/100% of your Intellect. Seal of Wisdom: restores mana equal to 25/50% of your Intellect. Seal of Righteousness, Command or Fury: deals Holy damage equal to 25/50% of your Intellect."
- **Problem.** A Holy Paladin casts heals, thus it has few weapon attacks. An active Seal gives it almost no value. Holy Strike (20 mana, 10 sec cooldown) has no value for a healer.
- **Model.** Champion of the Light (Retribution) gives spell damage from a % of Intellect. Sealed Strike uses the same stat for a heal, for mana and for damage, thus the values increase with gear.
- **Why this talent.** It gives the healer a choice in melee range, with one button. With Seal of Light, Holy Strike is a small instant party heal. With Seal of Wisdom, it is a mana button. With a damage Seal, it is a small Holy hit.
- **Decision of 2 December 2026: one effect for each Seal, from Intellect.** The talent does not trigger the Seal or the Judgement. Seal of the Crusader and Seal of Justice have no effect. This keeps the balance simple: each effect has one value.

**How it works**

- **Seal of Light.** Each Holy Strike heals the 5 party members for 100% of your Intellect: 438 each at 438 Intellect. One Flash of Light heals about 830 on one target. Thus Holy Strike is the better button when 2 or more party members have damage.
- **Seal of Wisdom.** Each Holy Strike restores 50% of your Intellect: 219 mana at 438 Intellect. With the live Seal effect and Judgement of Wisdom on the target, it is about 290 mana. This is the cost of about 2 casts of Flash of Light, for one global cooldown with no heal.
- **Damage Seals.** Each Holy Strike deals Holy damage equal to 50% of your Intellect: 128 at 255 Intellect (a Retribution character). This is a spell hit. It can miss and it can be a critical hit.
- **The effect does not depend on the weapon or on the Seal rank.** It comes on each Holy Strike that lands, while the Seal is active.
- **Rank 1 Seals.** The Paladin can use rank 1 of a Seal for a lower mana cost, with the full talent effect. Seal of Wisdom rank 1 costs 135 mana (rank 3: 200). For a healer, this gives 0–1 point. The rank 1 Seal effect is also smaller, thus the gain is small.

**Healing model, against the Druid, live version of 15 December, 715 healing power, 438 Intellect, 175%, 3 / 5 / 10 min**

| Holy Strikes that the Paladin uses | Seal | Raid | One tank |
| --- | --- | --- | --- |
| None (no Sealed Strike) | — | −11% / −8% / −11% | +19% / +25% / +25% |
| 30% | Seal of Light | −9% / −6% / −9% | +16% / +23% / +21% |
| 30% | Seal of Wisdom | −8% / −5% / −7% | +18% / +25% / +25% |
| **50%** | **Seal of Light** | **−8% / −4% / −7%** | **+15% / +21% / +19%** |
| **50%** | **Seal of Wisdom** | **−6% / −2% / −5%** | **+18% / +25% / +25%** |
| 100% (maximum) | Seal of Light | −5% / −1% / −3% | +11% / +17% / +14% |
| 100% (maximum) | Seal of Wisdom | −3% / +3% / +1% | +17% / +24% / +24% |

- **The values use 30–50% of the possible Holy Strikes.** A healer uses Holy Strike only in melee range, when the party has damage or when the mana is low. 100% is the maximum, not a real case.
- **Raids.** Seal of Light gives 3–4 points. Seal of Wisdom gives 5–6 points.
- **One tank.** Seal of Light decreases the tank healing by 4–6 points: the tank receives only 1/5 of the party heal, and Holy Strike uses a global cooldown. Seal of Wisdom changes the one-tank value by −1 to 0 points. Lower ranks already give the Paladin enough mana on one tank.
- **The one-tank lead.** The live lead is above the 20% limit (W14). Sealed Strike does not increase the lead. At 25% of Intellect, Seal of Wisdom gives +15% / +21% / +21% on one tank.
- **Fresh level 60 (300 Intellect), 50%.** Seal of Light: −11% / −7% / −11% in raids. Seal of Wisdom: −9% / −5% / −8% in raids and +16% / +23% / +22% on one tank. The talent has a small value with low gear, and no loss.
- **900 healing power and 550 Intellect, 50%.** Seal of Light: −7% / −3% / −5% in raids (without the talent: −12% / −9% / −12%). Seal of Wisdom: +18% / +25% / +26% on one tank (without the talent: +18% / +25% / +24%).
- **Overhealing.** The Seal of Light values use 25% overhealing, because the Paladin uses it after party damage. With 50% overhealing, the model does not use Seal of Light in raids.
- **Other values.** Seal of Light at 125% of Intellect gives −6% / −2% / −4% in raids at 50%: 2 points more than 100%. Seal of Wisdom at 75% of Intellect gives +21% / +28% / +28% on one tank. Thus Seal of Wisdom stays at 50%.
- **Model inputs.** Seal of Wisdom costs 200 mana and Seal of Light 210 mana for 30 sec. The Paladin keeps the Seal active only while it uses Holy Strike. The live Seal of Wisdom effect restores 90 mana (50% chance with a 2.0 speed weapon). Judgement of Wisdom gives 59 mana with a 50% chance. Judgement does not remove the Seal.

**Retribution and Protection (wowsims)**

| Build | Damage each sec | Against the Retribution build |
| --- | --- | --- |
| Retribution, 14/6/31 with Unsealed Wrath | 968 | — |
| 22/0/29, no Sealed Strike | 817 | −16% |
| 22/0/29 with Sealed Strike 2/2 | 841 | −13% |
| 27/0/24 (talent in row 6), no Sealed Strike | 823 | −15% |
| 27/0/24 with Sealed Strike 2/2 | 848 | −12% |
| 24/0/27 with Consecrated Ground 2/2 (Champion of the Light 2/4), no Sealed Strike | 844 | −13% |
| 24/0/27 with Consecrated Ground 2/2 and Sealed Strike 2/2 | 869 | −10% |

- **A Retribution build with Sealed Strike has 10–13% less damage** than the Retribution build. Sealed Strike gives it +3%. But it needs 22 Holy points, thus the build has no Unsealed Wrath (+13%) and no Precision.
- **Consecrated Ground.** It is in Holy row 5, the same row as Sealed Strike. With 2 more Holy points (24/0/27), the build takes it and keeps only 2/4 Champion of the Light. Consecrated Ground gives +5% to this build, and the default rotation casts Consecration. This is the best hybrid build: 869, 10% below Retribution.
- **Row 5 or row 6.** With the talent in row 6 (27 Holy points), the values are almost the same. Row 5 puts it near Holy Shock.
- **Protection** is not in this check. A tank with 22 Holy points has 29 Protection points. It keeps Holy Shield and Reckoning, but it has no Shieldsworn (31 points).
- **Sim.** wowsims Forever commit 9e2e0ef, default Retribution set and rotation, full buffs, one level 63 boss, 3 min, 500 fights. Patch: `models/wowsims-b2/patches/sealed_strike_ch11.patch` (flag `ZZINT=50`).

Model: `models/beta-30-oct/sealed_strike_ch11.py` and `models/beta-30-oct/tuning_dec15.py` (`--sealed`).
