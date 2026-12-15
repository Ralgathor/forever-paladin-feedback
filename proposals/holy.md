# Holy

The live version changes most of the Holy tree. Oath of Light, Boundless Light and the new Holy Power give the Paladin its single-target healing. The design goal of Holy is the best healer on one tank. The hotfixes of 15 December 2026 give Holy a large increase (estimate, Analysis, Healing, part 12). At a 175% critical heal, the live Paladin is now 19–25% above the Druid on one tank (W14). In raids, it is 8–11% below the Druid.

The same hotfixes decrease the mana cost of Light's Vigil by 20%. This is a part of Light's Vigil (C-H7), thus the live version adopts C-H7 in part. Holy now has two proposals: a stronger dispel on Purifying Power (C-H10) and a raid effect on Oath of Light (C-H12). The spell changes (C2, C4, C5) also apply to Holy.

- A stronger dispel: Cleanse and Purify remove one more effect, in place of a small mana cost decrease (Purifying Power, C-H10).
- Raid healing that keeps the tank as the main target: your critical heals on other targets also heal your Oath target for 100% of your Intellect (Oath of Light, C-H12).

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
| 4 (15) | Divine Precision, Infusion of Light, Oath of Light (C-H12) | 5 |
| 5 (20) | Consecrated Ground, Holy Shock, Boundless Light | 5 |
| 6 (25) | Holy Power | 5 |
| 7 (30) | Light's Vigil | 1 |

- Holy has 46 points, as in the live version.
- All talents keep their places and values of the live trees. Purifying Power (C-H10) and Oath of Light (C-H12) change their effects.

## C-H10. Purifying Power: one more effect (live: a mana cost decrease)

- **Live text.** "Reduces the mana cost of your Cleanse and Purify spells by 10/20% and reduces the cooldown of your Exorcism and Holy Wrath spells by 17/33%." 2 ranks, row 2.
- **Proposed text.** "Your Cleanse and Purify spells have a 50/100% chance to remove 1 additional effect, and the cooldown of your Exorcism and Holy Wrath spells is reduced by 17/33%."
- **Problem.** Cleanse and Purify cost 8% of the base mana (121 mana at level 60). The live talent saves 24 mana for each cast. This is a small value for 2 points, and it does not make the Paladin a better dispeller.
- **Model.** No model talent in another class yet. The talent keeps its live place, its 2 ranks and its Exorcism and Holy Wrath part.
- **Why this talent.** Purifying Power is the dispel talent of Holy. With 2/2, one cast removes 2 effects. The mana for each removed effect is then 61 (live talent: 97), and the time for each effect is half. The Paladin does not need the mana cost decrease after this change.
- **Not modeled.** The healing model has no dispel. The talent gives no healing value.
- **PvP.** One Cleanse removes 2 effects from an ally. Monitor it against classes with many Magic effects.

## C-H12. Oath of Light: critical heals on other targets heal the Oath target (live: no raid effect)

- **Live text.** "Swear an Oath to protect target ally for 1 hour, increasing the healing of your Holy Light on them by up to 600, your Flash of Light by up to 350, and your Holy Shock by up to 600. Only one Oath of Light may be sworn by the Paladin at any one time." 1 rank, row 4.
- **Proposed text.** "Swear an Oath to protect target ally for 1 hour, increasing the healing of your Holy Light on them by up to 600, your Flash of Light by up to 350, and your Holy Shock by up to 600. Additionally, your critical heals on other targets heal your Oath target for 100% of your Intellect. Only one Oath of Light may be sworn by the Paladin at any one time."
- **Wording.** The live text stays the same. The new effect is one more sentence that starts with "Additionally", as in Shieldsworn (Protection).
- **Problem.** In raids, the live Paladin is 8–11% below the Druid (715 healing power, 175%). Mana limits the raid case. On one tank, the Paladin is already 19–25% above the Druid (W14). Thus a raid change must not increase the one-tank lead.
- **Model.** Bloom (Druid, Restoration) heals for 100% of the Druid's Spirit when a Rejuvenation or Regrowth expires (wowsims EV-0274). It gives about 15% of the Druid healing in the logs. C-H12 uses the same type of value: a heal for 100% of a stat.
- **Why this talent.** Oath of Light is the single-target talent of Holy. With C-H12, the tank stays the main target of the Paladin when the Paladin heals the raid. The effect gives nothing on one tank, because all heals then go to the Oath target. Thus it closes the raid gap and keeps the one-tank lead. Illumination already uses critical heals as its trigger. The heal is a % of Intellect, thus it increases with gear.
- **New to Forever.** Beacon of Light (Wrath of the Lich King) copies each heal to a second target. C-H12 does not copy the heal. It gives a % of Intellect, only on a critical heal, with no new spell and no mana cost. The value follows Bloom, a Forever talent.

**Healing model, against the Druid, 3 / 5 / 10 min**

| Case | Raid | One tank |
| --- | --- | --- |
| Live (15 December), 715 healing power, 175% | −11% / −8% / −11% | +19% / +25% / +25% |
| **Oath of Light (C-H12), 715, 175%** | **−2% / +2% / −2%** | **+19% / +25% / +25%** |
| C-H12, 900 healing power, 550 Intellect | 0% / +3% / 0% | +18% / +25% / +24% |
| C-H12, 300 Intellect (fresh level 60) | −5% / −2% / −5% | +19% / +25% / +25% |
| C-H12, 50% overhealing on the Oath heal | −5% / −1% / −5% | +19% / +25% / +25% |
| C-H12, 50% of Intellect | −7% / −3% / −7% | +19% / +25% / +25% |
| C-H12, 200% | +5% / +8% / +5% | +25% / +32% / +31% |
| C-H12, 225% | +11% / +15% / +11% | +32% / +39% / +38% |

- **Raids.** The Paladin goes from 899 to 995 healing each sec in a fight of 3 min (Druid: 1,014). It is then 2% below to 2% above the Druid, 7–11% above the Shaman and 7% below to 5% above the Priest.
- **One tank.** The values do not change.
- **Spells.** The cast mix does not change. The effect does not make low ranks or cheap spells more useful: the trigger is a critical heal, not a cast.
- **Model rules.** The heal on the Oath target has 30% overhealing and no critical chance. Each critical heal counts one time: Light's Vigil counts each of its critical heals, and Divine Favor counts one.
- **PvP.** The Paladin can put the Oath on itself or on a partner. Each critical heal on another ally then heals the Oath target for about 440 (438 Intellect). With a critical chance near 25%, this is about 110 for each heal on another ally. Monitor it (W32).
- **Limits.** The model does not know how much damage the Oath target takes in raids. When the tank has full health, the Oath heal is overhealing. With 50% overhealing on the Oath heal, the raid values are 3–4 points lower.
